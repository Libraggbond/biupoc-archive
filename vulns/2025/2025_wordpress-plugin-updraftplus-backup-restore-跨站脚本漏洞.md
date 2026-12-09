---
title: WordPress plugin UpdraftPlus - Backup/Restore 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: FTP
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dyEEhwXUngoIQV74SdZvoG-4RBHddpMuGMw7oW0prWJj4YJlzLjfOkFB2EE-7RfIeJknT8gzhqsvuPU97jAUK7yDKakCFa-ermQUA7LQ6oQarqiI0A5J6lb0lQ
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/updraftplus/updraftplus-backuprestore-12412-reflected-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/updraftplus/vulnerability/wordpress-updraftplus-backup-restore-plugin-1-24-12-reflected-cross-site-scripting-vulnerability
- https://wpscan.com/vulnerability/e775c2d3-8fae-4d09-8a1d-d295e350ba89/
- https://www.knowsafe.com/ti/info/0/992784
- https://vulners.com/cvelist/CVELIST:CVE-2025-0215
- https://www.nsfocus.net/vulndb/63899
- https://avd.aliyun.com/detail?id=AVD-2017-18593
- https://cve.imfht.com/detail/CVE-2023-5982
---

# WordPress plugin UpdraftPlus - Backup/Restore 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dyEEhwXUngoIQV74SdZvoG-4RBHddpMuGMw7oW0prWJj4YJlzLjfOkFB2EE-7RfIeJknT8gzhqsvuPU97jAUK7yDKakCFa-ermQUA7LQ6oQarqiI0A5J6lb0lQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：FTP
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin UpdraftPlus - Backup/Restore 1.24.12及之前版本存在跨站脚本漏洞，该漏洞源于输入清理和输出转义不足，容易受到反射型跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/updraftplus/updraftplus-backuprestore-12412-reflected-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/updraftplus/vulnerability/wordpress-updraftplus-backup-restore-plugin-1-24-12-reflected-cross-site-scripting-vulnerability
- https://wpscan.com/vulnerability/e775c2d3-8fae-4d09-8a1d-d295e350ba89/
- https://www.knowsafe.com/ti/info/0/992784
- https://vulners.com/cvelist/CVELIST:CVE-2025-0215
- https://www.nsfocus.net/vulndb/63899
- https://avd.aliyun.com/detail?id=AVD-2017-18593
- https://cve.imfht.com/detail/CVE-2023-5982
