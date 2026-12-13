# Automatic Persistent Storage

The setting doesn't call into the engine when you toggle it. The dashboard
saves a flag, and the engine reads that flag during each deploy, where it
decides whether the deploy creates the storage links.

## Toggling It in the Dashboard

1. Open the Amezmo dashboard and choose the name of your application.
2. Above the horizontal tab navigation menu, choose the Production or Staging
   tab.
3. In the horizontal tab navigation menu, choose the **Deployments** tab.
4. Scroll down to the **Settings** section.
5. Toggle the **Automatic Persistent Storage** switch.

Each environment has its own setting, so turning it on for production leaves
your staging environments as they are. New applications start with the setting
on, and a new environment copies it from the environment you create it from.

Toggling the switch changes nothing on your instance right away. Your next
deploy picks up the new value. Releases already on the instance keep the links
they have, and a [rollback](../deployments/releases.md#rollbacks) doesn't
create or remove links.

## What a Deploy Does With It

When the setting is on, each deploy links directories in the new release to
the environment's
[persistent storage directory](../configuration/storage.md). In git deploys
this runs after the `after.pull` and `before.deploy` hooks, and before
`current` switches to the new release. In rolling deploys it runs after the
release is created, before the container restarts. Deploys from an uploaded
archive follow the git deploy order.

The links depend on your application type. The table shows production paths.
In a staging environment the links point at that environment's own storage
directory.

| Application type | Path in the release | Links to |
| --- | --- | --- |
| Laravel, Laravel Octane | `storage/app` | `/webroot/storage/app` |
| Laravel, Laravel Octane | `storage/logs` | `/webroot/storage/logs` |
| Laravel, Laravel Octane | `public/storage` | `storage/app/public` in the release |
| WordPress | `wp-content/uploads` | `/webroot/storage/uploads` |
| Craft CMS | `storage` | `/webroot/storage` |
| Drupal | `web/sites/default/files` | `/webroot/storage/files` |
| Bedrock | `web/app/uploads` | `/webroot/storage` |

For Laravel, the third link points at the first one, so files on the
`public` disk land in `/webroot/storage/app/public` and your site serves them
under `/storage`. Other application types, such as PHP, Symfony, and Backdrop,
get no links, so the setting has no effect on them. Link their storage from a
[deployment hook](../deployments/hooks/index.md) instead, as
[Setting up the storage directory](../how-to-guides/setting-up-the-storage-directory.md)
shows.

For each link, what the deploy does depends on what the release has at the
link's path:

| Case | What the deploy does |
| --- | --- |
| The path's parent directory isn't in the release | Skips only that link, warns about it in the deploy output, and links the rest |
| Nothing is at the path | Creates the link |
| You commit files at the path, like `wp-content/uploads/hero.txt` | Copies them into persistent storage first, as `www-data:deployer`, without overwriting files already there, then replaces the directory with the link |
| A link is at the path, such as one your hook created | Replaces it with its own link, and leaves whatever the old link pointed at as it is |
| A regular file sits where the link must go | Fails the deploy with an error naming the file, and deletes nothing |

Before it creates a link, the deploy creates the directory the link points at
if persistent storage doesn't have it yet, as on a new instance, so the link
never points at nothing. `www-data` and `deployer` are the user and group PHP
runs as.

For example, a Laravel release without a `storage` directory skips the
`storage/app` and `storage/logs` links, with a warning for each, but still
gets its `public/storage` link.

When a regular file is in the way, the deploy output shows this error, with
the file's full path in place of `<path>`: "`<path>` is a file in this
release, where Automatic Persistent Storage links a directory to persistent
storage. Remove it from the repository, or turn off Automatic Persistent
Storage."

> [!NOTE]
> Once a file is in persistent storage, later deploys don't update it. If you
> change a committed file under one of these paths, update the copy in
> persistent storage yourself.
