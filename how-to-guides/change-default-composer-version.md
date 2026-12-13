# Changing the Default Composer Version

> [!WARNING]
> This page is outdated, and the version setting it describes no longer
> applies. See [Composer](../php/composer.md) for the current behavior.

You can change the default [Composer](../php/composer.md) version that is used for
your automatic deployments.

## How to Change the Default Composer Version

1. Open the [Amezmo dashboard](/sites)
2. Choose the name of the application.
3. Above the horizontal tab navigation menu, click the Production **or** Staging tab.
4. In the horizontal tab navigation menu, choose the **Deployments** tab.
5. Scroll down to the **Settings** section.
6. Find the "Composer packages" switch.
    ![Deployments Settings section with the Composer packages switch.](https://cdn2.amezmo.net/assets/docs/composer-settings-switch.png){width=2314 height=134}
7. Click the **Settings** button on the far right
8. Choose your desired Composer version from the dropdown
9. Click **Save**


After you change it, the version you selected is used for
[automatic Composer installs](../deployments/automatic-composer-installs.md)
and is available in your [deployment hooks](../deployments/hooks/index.md).
