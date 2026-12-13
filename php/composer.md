# Composer

Every PHP instance has Composer 2 installed as the ``composer`` command. Use
it in [deployment hooks](../deployments/hooks/index.md) or over
[SSH](../instances/ssh.md).

The installed release is from the Composer 2.2 long-term support line.
Commands that Composer added after 2.2, such as ``composer audit``, aren't
available. To see the exact release, use the
[inspection commands](command-line.md#inspecting-your-instance).

Composer resolves and checks packages against the environment's
[PHP version](versions.md).

## Composer on Deploy

A deployment can install your packages for you.
[Automatic Composer package management](../deployments/automatic-composer-installs.md)
has the command it runs and what happens when the install fails. For the
failures you are most likely to see, go to
[PHP troubleshooting](troubleshooting.md#composer-fails-during-a-deployment).

Commit your ``composer.lock`` file. The install reads it, so every deployment
gets the versions you tested.

## Optimizing the Autoloader

The command a deployment runs doesn't optimize the autoloader. To get an
optimized class map on every install, set it in ``composer.json``:

{title="composer.json"}
```json
{
    "config": {
        "optimize-autoloader": true
    }
}
```

## Running Composer Yourself

To control the install, turn automatic installs off and run Composer from a
deployment hook. See
[Installing Composer and NPM dependencies](../deployments/dependencies.md).
The hook [environment variables](../deployments/hooks/index.md#environment-variables)
include the one that sets Composer's memory limit.

## How-to Guides

- [Enable or disable automatic Composer installs](../how-to-guides/disable-automatic-composer-installs.md)
