# Storage

Storage on Amezmo is designed for data in which you need to persist between deployments. This data
may be user uploaded content, or files that you've uploaded via your application. Nonetheless, the data needs to be available in the same place regardless of which version of your application
is currently [released](../deployments/directories.md).

See the [persistent storage](../configuration/storage.md) page for the
directory layout and file permissions, and the
[Setting up the storage directory](../how-to-guides/setting-up-the-storage-directory.md)
guide for application specific instructions.

## In This Section

### Automatic Persistent Storage

Turn on [Automatic Persistent Storage](automatic-persistent-storage.md) and
each deploy links your framework's storage directories to persistent storage,
with no deployment hook. It covers Laravel, Laravel Octane, WordPress, Craft
CMS, Drupal, and Bedrock.
