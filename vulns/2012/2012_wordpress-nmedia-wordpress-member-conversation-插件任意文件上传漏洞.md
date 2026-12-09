---
title: WordPress ‘Nmedia WordPress Member Conversation’ 插件任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: wordpress
product: WordPress
published: '2012-06-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TuqZHqUxcEhew_Yba0B_WkKnTp4Ngt3G5MeBejnraeWKfBs5dNPwi7vmcPxvEx1e9vi1S3ufhOGiDEU_TzlZMEuIOrLp3C60jhNFrUQVycw4H7uijs8EFCAzHieXPfVcIPJtPg
references:
- https://nvd.nist.gov/vuln/detail/CVE-2012-3577
- https://www.exploit-db.com/exploits/37353
- https://www.invicti.com/web-application-vulnerabilities/wordpress-plugin-nmedia-wordpress-member-conversation-doupload-php-arbitrary-file-upload-1-3
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-nmedia-wordpress-member-conversation-doupload-php-arbitrary-file-upload-1-3/
- https://wpscan.com/vulnerability/7df0e867-494e-444b-aa98-33ea51714a15/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wordpress-member-private-conversation/nmedia-wordpress-member-conversation-14-arbitrary-file-upload
- https://security.zone.ci/aliyun/ali_nvd/208809.html
- http://packetstormsecurity.org/files/113287/WordPress-Nmedia-WP-Member-Conversation-1.35.0-Shell-Upload.html
---

# WordPress ‘Nmedia WordPress Member Conversation’ 插件任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TuqZHqUxcEhew_Yba0B_WkKnTp4Ngt3G5MeBejnraeWKfBs5dNPwi7vmcPxvEx1e9vi1S3ufhOGiDEU_TzlZMEuIOrLp3C60jhNFrUQVycw4H7uijs8EFCAzHieXPfVcIPJtPg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：WordPress
- **收录日期**：2012-06-17
- **PoC 状态**：Not yet public

## 描述

WordPress是WordPress软件基金会的一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。 WordPress的Nmedia WordPress Member Conversation插件中的doupload.php中存在任意文件上传漏洞，该漏洞源于对用户提供的输入未经充分过滤。攻击者可利用该漏洞在Web服务器进程上下文中上传并运行任意PHP代码，这可能有助于未授权访问或权限提升，也可能执行其他的攻击。Nmedia WordPress Member Conversation 1.4版本中存在该漏洞，其他版本也可能受到影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2012-3577
- https://www.exploit-db.com/exploits/37353
- https://www.invicti.com/web-application-vulnerabilities/wordpress-plugin-nmedia-wordpress-member-conversation-doupload-php-arbitrary-file-upload-1-3
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-nmedia-wordpress-member-conversation-doupload-php-arbitrary-file-upload-1-3/
- https://wpscan.com/vulnerability/7df0e867-494e-444b-aa98-33ea51714a15/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wordpress-member-private-conversation/nmedia-wordpress-member-conversation-14-arbitrary-file-upload
- https://security.zone.ci/aliyun/ali_nvd/208809.html
- http://packetstormsecurity.org/files/113287/WordPress-Nmedia-WP-Member-Conversation-1.35.0-Shell-Upload.html
