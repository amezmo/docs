# Releases

After a [successful deployment](directories.md#successful-deployments), the
deployment is considered a release. A release is promoted to the current
release if the deployment has succeeded. For how PHP's compiled-script cache
treats a new release, see [OPcache](../php/settings.md#opcache).

## Rollbacks

Amezmo defines a release "Rollback" as changing the active release to a
previous release. Rolling back your current release to a previous release does
not trigger a new deployment. A rollback is an atomic operation. Your web
application will begin serving files from your previous release immediately.
Your workers are also reloaded after your symbolic link is updated. See below
for the list of hooks Amezmo will look for when you execute a rollback
operation. A rollback keeps the storage links the release was deployed with, as
[Automatic Persistent Storage](../storage/automatic-persistent-storage.md)
describes.

## Hooks

Upon rolling back your current release, Amezmo will execute the following
scripts:

| Hook                    | Description |
| ----------------------- | ----------- |
| .amezmo/rollback/before | This script is executed before Amezmo updates your [current release directory](directories.md) (Live) |
| .amezmo/rollback/after  | This script is executed after the symbolic link directory is updated. |

> [!NOTE]
> The scripts that are executed are the scripts defined in your **current**
> release. This means that when you execute a rollback, the scripts that will
> run are the ones that exist in your current release directory, not the target
> rollback.
