# Persistent storage

The `/webroot/storage` directory is available for your **production** persistent storage needs. By default,
this directory is created for you when you launch an instance. You should configure your application to
write files to this directory if you need to persist user uploaded content, or other files across deployments.

The path to this directory is also exposed as the `STORAGE_DIRECTORY` variable in your [dotenv configuration](dotenv.md).

For your staging environments, the persistent storage directory follows the same pattern
and it's located under `/webroot/$stagingRootDirectory/storage`.
To find the value of `$stagingRootDirectory`, search for "Storage directory"
under your Git tab in the Amezmo Dashboard

To link each deployment to your persistent storage directory automatically,
turn on
[Automatic Persistent Storage](../storage/automatic-persistent-storage.md).
For an application type it doesn't cover, link the directory from a hook as
[Setting up the storage directory](../how-to-guides/setting-up-the-storage-directory.md)
describes.

## Directory layout

{title="/webroot directory layout"}
```bash
/webroot
    |----logs
    |----storage
    |-------public
    |----current -> /webroot/release/deployment_${sequence_number}.${short_commit_id}
    |----release
    |-------deployment_${sequence_number}.${short_commit_id}
    |-------deployment_${sequence_number}.${short_commit_id}
```

By default, `/webroot/storage` is owned by user `deployer` and group `www-data`.
All files and directories written to `/webroot/storage` will inherit the group of`www-data`.

As part of the deployment process, Amezmo will run a chmod across your target deployment directory. This ensures that
any files created from your hooks will have correct and expected permissions. Amezmo ensures the owner/group is
`www-data:deployer`. This allows for expected permissions across all areas of your application.

The `/webroot/storage/public` is created for [public file uploads](public-directory.md). Files uploaded to
this directory can be accessible from your domain by creating a symbolic link
from  `/webroot/storage/public` to `/webroot/current/public`.
See the [public directory documentation](public-directory.md) for more details.

## Resources

- [How to Persist Storage Across PHP Deployments on Amezmo Part 1](https://www.youtube.com/watch?v=A-iBIfch6Bw) **Video**
- [How to Change the Default Storage Path in Laravel](https://www.amezmo.com/blog/how-to-change-the-default-storage-path-in-laravel/)
- [Laravel deployment hook for persistent storage](https://github.com/amezmo/demo.amezmo.com/blob/master/.amezmo/before.deploy)
- [Craft CMS deployment hook for persistent storage](https://github.com/amezmo/craftcms-demo/blob/master/.amezmo/before.deploy)
