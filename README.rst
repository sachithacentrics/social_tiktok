============
Social TikTok
============

.. |badge1| image:: https://img.shields.io/badge/licence-OPL--1-blue.svg
    :alt: License: OPL-1

.. |badge2| image:: https://img.shields.io/badge/odoo-19.0-blueviolet.svg
    :alt: Odoo 19.0

|badge1| |badge2|

Connect your TikTok creator or business account to Odoo's **Social Marketing** app.
Schedule video posts, monitor engagement (likes, comments, shares, views), and manage
multiple TikTok accounts — all from within Odoo.

**Features**

* Connect one or more TikTok accounts via OAuth 2.0 authorization code flow
* Publish video posts to TikTok from the Social Marketing composer
* Set per-post privacy level: Public, Friends, Followers, or Private
* Pull the account's latest published videos into the Social Marketing feed stream
* Display engagement stats on stream cards: likes, comments, shares, and views
* Sync follower count and total likes to the Social Accounts dashboard
* Store TikTok App credentials securely in Odoo system parameters (Settings UI)
* Auto-create a User Videos stream when a TikTok account is first linked
* Token refresh support to renew expired access tokens programmatically

**Table of contents**

.. contents::
   :local:

Requirements
============

* Odoo 19.0 with the **Social Marketing** (``social``) module installed
* A TikTok creator or business account
* A TikTok developer app registered at `developers.tiktok.com <https://developers.tiktok.com>`_
  with **Login Kit** and **Content Posting API** products enabled

Configuration
=============

Step 1 — Register a TikTok Developer App
-----------------------------------------

1. Log in to `developers.tiktok.com <https://developers.tiktok.com>`_.
2. Click **Manage apps** → **Create app**.
3. Under **Add products**, enable:

   * **Login Kit**
   * **Content Posting API**

4. In **App settings → Redirect URI / domain**, add::

      https://<your-odoo-domain>/social_tiktok/callback

5. Copy your **Client Key** and **Client Secret** from the app dashboard.

Step 2 — Enter Credentials in Odoo
------------------------------------

1. Go to **Settings** → scroll to the **Social Marketing** section.
2. Locate the **TikTok Developer Account** block.
3. Enter your **TikTok Client Key** and **TikTok Client Secret**.
4. Click **Save**.

Usage
=====

Connecting a TikTok Account
-----------------------------

1. Open **Social Marketing → Accounts**.
2. Click the **TikTok** media card.
3. Click **Add Account** — you will be redirected to TikTok's login and authorisation page.
4. Grant the requested permissions.
5. After approval you are redirected back to Odoo and the account appears in the accounts list.

A **User Videos** stream is created automatically for the new account.

Publishing a Video Post
------------------------

1. Go to **Social Marketing → Posts → New**.
2. In **Accounts**, select your TikTok account.
3. *(Optional)* Enable **Split per media** to enter TikTok-specific content separately.
4. Open the **TikTok** tab:

   * Enter a **Caption / Title** (maximum 150 characters).
   * Click **Add a file** to attach the **video file** you want to post.
   * Select a **Privacy** level (Public / Friends / Followers / Private).

5. Set a scheduled date or click **Post Now** to publish immediately.

.. note::
   TikTok posts require a video file. Text-only and image-only posts are not
   supported by TikTok's Content Posting API.

Viewing the Feed Stream
------------------------

1. Open **Social Marketing → Feed**.
2. TikTok video cards appear in the kanban board showing:

   * Video thumbnail (cover image)
   * Caption / title
   * Likes, comments, shares, and views counts

3. Click the **comments icon** on a TikTok card to open the video on TikTok.com.

.. note::
   In-app comment management is not available for TikTok. Reading and posting
   comments requires the TikTok Research API, which is a separate approval process
   outside the standard Content Posting API.

Refreshing Account Statistics
------------------------------

1. Go to **Social Marketing → Accounts**.
2. Select your TikTok account.
3. Click **Refresh Statistics** to pull the latest follower count and total likes
   from the TikTok API.

Known Limitations
=================

+----------------------------------------------+-----------------------------------------------+
| Limitation                                   | Reason                                        |
+==============================================+===============================================+
| Video-only posts                             | TikTok Content API does not support text-only |
|                                              | or image posts                                |
+----------------------------------------------+-----------------------------------------------+
| No in-app comment management                 | Comment read/write requires TikTok Research   |
|                                              | API (separate approval)                       |
+----------------------------------------------+-----------------------------------------------+
| No engagement trend percentages             | Historical data not exposed in standard API   |
+----------------------------------------------+-----------------------------------------------+
| Access token expiry (24 h)                  | Re-authorise the account when prompted or     |
|                                              | call ``_tiktok_refresh_access_token()``       |
+----------------------------------------------+-----------------------------------------------+

Bug Tracker
===========

Bugs are tracked on the module's issue tracker. In case of trouble, please check
there if your issue has already been reported.

Credits
=======

Authors
-------

* Centrics Business Solutions (Pvt) Ltd

Contributors
------------

* Centrics Business Solutions (Pvt) Ltd

Maintainers
-----------

This module is maintained by Centrics Business Solutions (Pvt) Ltd.

For support and more information, please visit http://www.centrics.cloud/
