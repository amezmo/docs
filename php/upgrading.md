# Upgrading PHP

Moving an application to a newer PHP version takes two things: code and
dependencies that support the new version, and a place to prove it before
production changes. Staging is that place. The procedure below relies on how
a [PHP version](versions.md) is scoped.

## Before You Switch

Check what your dependencies allow. From your project, ask Composer which
packages block the version you want:

{title="Find packages that block PHP 8.3"}
```bash
$ composer why-not php 8.3
```

If it lists no packages, nothing in your lock file rules the version out.
Otherwise, update the packages it lists first.

Also check two places in ``composer.json``:

- ``require.php`` is the range of PHP versions your application accepts. Widen
  it to include the new version.
- ``config.platform.php`` pins the version Composer resolves packages for. If
  you set it, raise it to the new version, or Composer keeps choosing packages
  for the old one.

Then list the extensions your application needs. You confirm them on staging
in the next section, and
[Extensions](extensions.md#checking-an-environment) explains why that check
is per version.

## Try It on Staging

Change the staging environment to the new version first. See
[Changing PHP versions](../how-to-guides/changing-php-versions.md). Then
confirm the version and the extensions with the
[inspection commands](command-line.md#inspecting-your-instance).

Next, deploy your branch to staging. If the deployment fails in the Composer
step, see
[PHP troubleshooting](troubleshooting.md#composer-fails-during-a-deployment).

After the deployment, check from the release directory that the installed
packages match the platform:

{title="Check platform requirements"}
```bash
$ composer check-platform-reqs
```

Then exercise the application:

- Run your test suite and load the main pages.
- Let your cron entries and workers run at least once.
  [PHP on the command line](command-line.md#where-it-runs) lists what else
  runs outside a web request.
- Read the server logs and your application logs on the
  [Logs](../logs/index.md) tab, and look for errors and deprecation notices
  that the old version didn't raise.

## Switch Production

When staging is clean, change the production environment the same way and
deploy. Read
[what the change does to a running environment](versions.md#changing-the-version)
first, and pick your time.

## Going Back

The previous version stays installed. To go back, change the environment to
the old version with the same steps. If you updated ``composer.lock`` for the
new version, deploy a commit whose lock file still supports the old one.
