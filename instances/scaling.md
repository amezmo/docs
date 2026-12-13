# Scaling

Amezmo provides the ability for you to upgrade your instance configuration at anytime.
Upgrades can be necessary for times when you need more memory, or computing power.

You can also downgrade your instance
to a lower instance configuration. This can be useful for when you do not need the computing power offered by a higher instance
type.

## How to upgrade/downgrade

Upgrading or downgrading your instance can be done in one click. Upgrade by going to the Overview page.
Once you've decided which instance type you'd like to have, click the blue "Next" button.

![Instance type section with the current Amezmo 512 type selected and the larger types beside it.](https://cdn2.amezmo.net/assets/docs/Upgrade.png){width=1902 height=892}


After you've chosen your desired instance type and have clicked the button, you'll be prompted for confirmation.
Click the blue "Upgrade/Downgrade Instance"  button, and your instance will be queued for reformation.

![Instance resize dialog showing the new charges and the Confirm button.](https://cdn2.amezmo.net/assets/docs/ConfirmUpgrade.png){width=1902 height=986}

## PHP Limits and the Instance Type

For a PHP application, some limits follow the instance type.
[PHP-FPM workers](../php/php-fpm.md) and
[PHP settings](../php/settings.md#values-that-follow-your-instance-type)
say which ones. If requests fail with a memory error,
[PHP troubleshooting](../php/troubleshooting.md#allowed-memory-size-exhausted)
covers what to try before you scale.

## FAQ

### Will I Be Charged for Upgrading?

If your instance is upgraded to a higher tier, you will be charged the price difference between your current instance,
and your new instance price.

### How Long Does It Take to Upgrade or Downgrade?

Upgrading or downgrading your instance happens asynchronously. Your upgrade request will be queued as a job to the Amezmo
worker process, which will then handle the instance resize.

### Will Upgrading to a Bigger Server Configuration Require Downtime?

In some cases, yes, but Amezmo will prompt you with a confirmation if downtime will be required. A small amount of downtime
is required if the instance is being changed to a smaller instance type.
