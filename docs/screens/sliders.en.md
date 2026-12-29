---
layout: page
title: Sliders
parent: Display
permalink: /sliders/
page_id: sliders
nav_order: 300
---

# Sliders

A **slider** is a series of images — the sponsors, photos of the tournament, posters of the events to come — that a **Slider** screen shows one after the other, by itself.

There are two things to tell apart:

- the **slider** holds the images. The sliders are available for all the events of the application, so that the sponsors of the club are entered once;
- the **slider screen** belongs to an event, shows one slider and decides how: the time each image stays, their order, the number of images shown at a time. Several screens can show the same slider, each in its own way.

---

## Showing a slider {#showing-a-slider}

Click **Create a screen** on the **Display → Screens** tab, choose the <i class="bi-images"></i> **Slider** type, then the slider to show. If there is none yet, the **Sliders** button, beside the list, opens the page where you [create one](#creating-a-slider).

When you choose the slider, the screen takes its settings, and you can then change them for this screen only:

- **Seconds per image** — how long each image is shown, 15 seconds unless you change it;
- **Transition between the images** — a fade, a slide or a wipe from the right, a fade and zoom, or no transition;
- **Number of rows** and **Number of columns** — to show several images at a time, up to 10 rows and 10 columns. Several columns suit portrait images on a landscape screen, and several rows suit landscape images on a portrait screen;
- **Random order** — instead of the order of the slider. An image is only shown again once a quarter of the images have been shown since;
- **Background of the images** — what fills the screen around an image that has not the same shape: a **blurred** copy of the image, a colour **set from the images**, that of the edges of each one, or **a single background colour** for all of them.

On an existing screen, changing the settings of the slider does not change those of the screen. To take them, click **Default values of the slider**, on the right of **Layout**. With [Live update]({% link docs/screens/screens.en.md %}#live-update) turned on, the devices showing the screen follow your changes as you make them.

A slider screen is opened, put in a [menu]({% link docs/screens/menus.en.md %}) or sent to a [channel]({% link docs/screens/display-controllers.en.md %}) like any other screen.

{: .note }
> :information_source: A slider screen cannot go through a [rotator]({% link docs/screens/rotators.en.md %}), since it already changes its images by itself. To show one image among the other screens of a rotator, use an **Image** screen.

---

## Creating a slider {#creating-a-slider}

The sliders are managed on a page of their own, opened with the **Sliders** button in the window of a slider screen. Since they are shared by all the events, only the organisers can open it: see the [access levels]({% link docs/network/access-levels.en.md %}). Those who only manage the screens choose among the existing sliders.

Click **New slider** and give it a name. You can then fill in:

- its **Properties** — its name, a description and its creator, shown on its card in the list of the sliders;
- the **Default properties of the screens** — the settings a new slider screen starts with, described [above](#showing-a-slider). The images of the gallery are shown on the background you choose.

Click **Save** to keep them. The changes made to the images are saved at once.

### Adding images {#adding-images}

- **From files** — choose one or several images, or a **zip archive** of images, all of which are added at once.
- **From a URL** — the image is downloaded and stored with the slider. It is then shown without the Internet, and does not follow the changes made to it on its website.

Large photos are reduced to the size of a screen when they are added, so that they load quickly. The files that are not images are left out, and named in a message.

### Sorting and removing images {#sorting-and-removing-images}

In the **Gallery**, drag the images to change their order, or click **Sort alphabetically** to sort them by file name. Tick the images to remove, or **Select all**, then click **Delete**.

{: .note }
> :information_source: Any change made to the images of a slider shows on the screens of every event using it.

---

## Copying a slider to another computer {#copying-a-slider}

An event stores the name of its sliders, not their images. If you take an event to another computer, take its sliders too: click <i class="bi-download"></i> **Export** on the card of the slider, which downloads a zip archive, then choose **Import a slider**, in the menu of the **New slider** button, on the other computer. If the slider was renamed since it was created, or if the other computer already has one of the same name, choose it again in the window of the screen.

Each slider is a folder of `custom/sliders`, in the folder of _Sharly Chess_, holding its images and a `slider.toml` file. A screen whose slider is missing says so instead of showing images.

The card of a slider also has buttons to **duplicate** it and to **delete** it. A deleted slider is deleted for all the events.
