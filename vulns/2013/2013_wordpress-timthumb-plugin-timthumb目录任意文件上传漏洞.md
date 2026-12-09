---
title: WordPress Timthumb Plugin timthumb目录任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: wordpress
product: WordPress
published: '2013-10-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/m-WPi8yIhUfCChRxgm2tVGzvSVWPyrkmOr33dETOE2UmLkFuLdE3CVLwHxdVCd04e_N_QW7uoE-tpUT7g7rPGKnAWfzfyXF6e_GysyQh1AZA0UssMJg
references:
- https://www.tenablecloud.cn/plugins/nessus/56735
- https://zmingcx.com/timthumb-webshots.html
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-user-avatar-timthumb-arbitrary-file-upload-1-3-7/
- https://lcx.cc/post/1994/
- https://www.ihonker.com/thread-3319-1-1.html
- https://www.anquanke.com/post/id/84018
- https://www.shellcodes.org/Hacking/Wordpress_TimThumb_WebShot%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90.html
- https://www.exploit-db.com/exploits/17872
- https://www.zero-day.cz/database/354/
- https://thehackernews.com/2014/06/zero-day-timthumb-webshot-vulnerability.html
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=27887
- https://hackertarget.com/feed-splunk-timthumb-attacks/
- https://getshieldsecurity.com/blog/rectify-wordpress-timthumb-hack-guide/
---

# WordPress Timthumb Plugin timthumb目录任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/m-WPi8yIhUfCChRxgm2tVGzvSVWPyrkmOr33dETOE2UmLkFuLdE3CVLwHxdVCd04e_N_QW7uoE-tpUT7g7rPGKnAWfzfyXF6e_GysyQh1AZA0UssMJg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：WordPress
- **收录日期**：2013-10-27
- **PoC 状态**：Not yet public

## 描述

WordPress是WordPress软件基金会的一套使用PHP语言开发的博客平台，该平台支持在PHP和MySQL的服务器上架设个人博客网站。TimThumb（又名timthumb.php）是其中的一个缩略图生成脚本，它可对动态图像进行裁剪、缩放和调整操作。TimThumb 2.0之前的版本中存在远程代码执行漏洞，该漏洞源于脚本没有正确检查远程缓存的文件。远程攻击者可借助特制的URL利用该漏洞上传并执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenablecloud.cn/plugins/nessus/56735
- https://zmingcx.com/timthumb-webshots.html
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-user-avatar-timthumb-arbitrary-file-upload-1-3-7/
- https://lcx.cc/post/1994/
- https://www.ihonker.com/thread-3319-1-1.html
- https://www.anquanke.com/post/id/84018
- https://www.shellcodes.org/Hacking/Wordpress_TimThumb_WebShot%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90.html
- https://www.exploit-db.com/exploits/17872
- https://www.zero-day.cz/database/354/
- https://thehackernews.com/2014/06/zero-day-timthumb-webshot-vulnerability.html
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=27887
- https://hackertarget.com/feed-splunk-timthumb-attacks/
- https://getshieldsecurity.com/blog/rectify-wordpress-timthumb-hack-guide/
