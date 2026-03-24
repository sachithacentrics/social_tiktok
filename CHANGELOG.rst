=========
Changelog
=========

19.0.1.0.0 (2026-03-24)
========================

**Features**

* Connect TikTok accounts to Odoo Social Marketing via OAuth 2.0 authorization code flow
* Publish video posts to TikTok with title, privacy level, and video file attachment
* Pull the account's latest published videos into a Social Marketing feed stream
* Display engagement stats on stream cards: likes, comments, shares, and views
* Sync follower count and total likes to the Social Accounts dashboard
* Set per-post privacy level: Public, Friends, Followers, or Private
* Auto-create a User Videos stream when a TikTok account is first linked
* Store TikTok Client Key and Client Secret via the Settings UI

**Technical**

* Extend ``social.media`` with ``media_type='tiktok'`` and TikTok API endpoint constants
* Extend ``social.account`` with ``tiktok_account_id``, ``tiktok_access_token``, and ``tiktok_refresh_token`` fields
* Extend ``social.live.post`` with 2-step video publish flow (init + FILE_UPLOAD via PUT)
* Extend ``social.post`` with ``tiktok_video_ids`` (Many2many ``ir.attachment``) and ``tiktok_privacy_level``
* Extend ``social.post.template`` with ``tiktok_title``, ``tiktok_video_ids``, ``tiktok_privacy_level``, and ``has_tiktok_account`` computed fields
* Extend ``social.stream`` with ``_fetch_tiktok_user_videos()`` using ``/v2/video/list/``
* Extend ``social.stream.post`` with ``tiktok_video_id``, ``tiktok_likes_count``, ``tiktok_comments_count``, ``tiktok_shares_count``, and ``tiktok_views_count`` fields
* Extend ``res.config.settings`` to expose TikTok credentials via ``ir.config_parameter``
* Add OAuth callback controller at ``/social_tiktok/callback`` with CSRF state validation
* Add stub ``/social_tiktok/get_comments`` JSON-RPC route (comment API not available in standard TikTok API)
* Map ``_message_fields()`` for TikTok: ``'tiktok' → 'tiktok_title'``
* Add ``tiktok_preview`` QWeb server-side template for the post-composer preview panel
* Patch ``StreamPostKanbanRecord`` (OWL) to open TikTok.com on comments click
* Add TikTok brand icon (SVG) and module description icon
* Seed ``social.media`` record and ``social.stream.type`` (User Videos) via ``social_media_data.xml``
