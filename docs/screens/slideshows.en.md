---
layout: page
title: Slideshows
parent: Display
permalink: /slideshows/
page_id: slideshows
nav_order: 300
---

# Slideshows

A **slideshow** is a series of images — the sponsors, photos of the tournament, posters of the events to come — that a **Slideshow** screen shows one after the other, by itself.

There are two things to tell apart:

- the **slideshow** holds the images. The slideshows are available for all the events of the application, so that the sponsors of the club are entered once;
- the **slideshow screen** belongs to an event, shows one slideshow and decides how: the time each image stays, their order, the number of images shown at a time. Several screens can show the same slideshow, each in its own way.

---

## Showing a slideshow {#showing-a-slideshow}

Click **Create a screen** on the **Display → Screens** tab, choose the <i class="bi-images"></i> **Slideshow** type, then the slideshow to show. If there is none yet, the <i class="bi-images"></i> button, beside the list, opens the page where you [create one](#creating-a-slideshow).

When you choose the slideshow, the screen takes its settings, and you can then change them for this screen only:

- **Columns** and **Rows** — to show several images at a time, up to 10 rows and 10 columns. The images fill each column from top to bottom, then go on to the next one; the places without an image stay empty. Several columns suit portrait images on a landscape screen, and several rows suit landscape images on a portrait screen;
- **Delay (seconds)** — how long each image is shown, 15 seconds unless you change it. With 0, the images do not change automatically: the screen keeps the first ones;
- **Transition** — a fade, a slide or a wipe from the right, a fade and zoom, or no transition between the images;
- **Multi-column transition** — what changes each time when several columns are shown: **Replace all the images**, which is the choice made unless you change it, or **Shift one column to the left**, the images of the new column coming in on the right. The images only shift when the slideshow has more of them than the screen shows, and this setting is disabled with a single column;
- **Random order** — instead of the order of the slideshow. An image is only shown again once a quarter of the images have been shown since;
- **Background of the images** — what fills the screen around an image that has not the same shape: a **blurred** copy of the image, which is the choice made unless you change it, a colour **set from the images**, that of the edges of each one, or **a single background colour** for all of them, white unless you choose another one.

The **Navigation buttons**, turned on unless you change them, are two buttons on the edges of the screen that show the previous and the next images. Each screen has its own choice. With a delay of 0, they let you change the images by hand. They do not appear when all the images fit on the screen.

The **Preview**, beside the settings, plays the slideshow the way they say, as in the [editor of the slideshows](#previewing-a-slideshow).

On an existing screen, changing the settings of the slideshow does not change those of the screen. To take them, click **Default values of the slideshow**, on the right of **Layout**. With [Live update]({% link docs/screens/screens.en.md %}#live-update) turned on, the devices showing the screen follow your changes as you make them.

A slideshow screen is opened, put in a [menu]({% link docs/screens/menus.en.md %}) or sent to a [channel]({% link docs/screens/display-controllers.en.md %}) like any other screen.

{: .note }
> :information_source: A slideshow screen cannot go through a [rotator]({% link docs/screens/rotators.en.md %}), since it already changes its images by itself. To show one image, or the pages of a PDF document, among the other screens of a rotator, use an [**Image** screen]({% link docs/screens/screens.en.md %}#image-screens).

---

## Creating a slideshow {#creating-a-slideshow}

The slideshows are managed on a page of their own, opened with the **Slideshows** link of the sidebar, or with the <i class="bi-images"></i> button in the window of a slideshow screen. Since they are shared by all the events, only the organisers can open it: see the [access levels]({% link docs/network/access-levels.en.md %}). Those who only manage the screens choose among the existing slideshows.

Click **New slideshow** and give it a name. You can then fill in:

- its **Properties** — its name, a description and its creator, shown on its card in the list of the slideshows;
- the **Layout (default values)** — the columns, the rows and the background of the images;
- the **Image sequence (default values)** — the delay, the transition, the multi-column transition and the random order.

The default values are the settings a new slideshow screen starts with, described [above](#showing-a-slideshow).

Click **Save** to keep them. The changes made to the images are saved at once.

### Previewing the slideshow {#previewing-a-slideshow}

The **Preview** plays the slideshow as you change its settings, before you save them. A bar below it shows the time left before the next image. The <i class="bi-chevron-left"></i> and <i class="bi-chevron-right"></i> buttons show the previous and the next images without waiting, even with a delay of 0. Choose the **Format** of the screen it is meant for: landscape or portrait, 16:9 or 4:3.

### Adding images {#adding-images}

- **From files** — choose one or several images, or a **zip archive** of images, all of which are added at once.
- **From a URL** — the image is downloaded and stored with the slideshow. It is then shown without the Internet, and does not follow the changes made to it on its website.

Large photos are reduced to the size of a screen when they are added, so that they load quickly. The files that are not images are left out, and named in a message.

### Viewing, sorting and removing images {#sorting-and-removing-images}

The images of the **Gallery** are shown on the background you choose. Click one to see it larger. The <i class="bi-chevron-left"></i> and <i class="bi-chevron-right"></i> buttons, or the ← and → keys, then show the previous and the next images. The **Delete** button of this window removes the image shown at once, without asking for confirmation, and goes on with the next one.

Drag the images to change their order, or click **Sort alphabetically** to sort them by file name. Tick the images to remove, or **Select all**, then click **Delete**.

{: .note }
> :information_source: Any change made to the images of a slideshow shows on the screens of every event using it.

---

## Copying a slideshow to another computer {#copying-a-slideshow}

An event stores the name of its slideshows, not their images. If you take an event to another computer, take its slideshows too: click <i class="bi-download"></i> **Export** on the card of the slideshow, which downloads a zip archive, then choose **Import a slideshow**, in the menu of the **New slideshow** button, on the other computer. If the slideshow was renamed since it was created, or if the other computer already has one of the same name, choose it again in the window of the screen.

Each slideshow is a folder of `custom/slideshows`, in the folder of _Sharly Chess_, holding its images and a `slideshow.toml` file. A screen whose slideshow is missing says so instead of showing images.

The card of a slideshow also has buttons to **duplicate** it and to **delete** it. A deleted slideshow is deleted for all the events.

---

## Slideshow library {#slideshow-library}

These slideshows are ready to use. Click the name of a slideshow to download its zip archive, then choose **Import a slideshow**, in the menu of the **New slideshow** button.

| Name | Description |
|---|---|
| [World Champions (men)](/assets/slideshows/history_world_champions_m.en.zip) | Portraits of the men's World Chess Champions. |
| [Women's World Champions](/assets/slideshows/history_world_champions_w.en.zip) | Portraits of the Women's World Chess Champions. |
| [World Champions (men and women)](/assets/slideshows/history_world_champions.en.zip) | Portraits of the men's and Women's World Chess Champions. |
| [The history of chess](/assets/slideshows/history.en.zip) | The history of chess through its great international figures. |
