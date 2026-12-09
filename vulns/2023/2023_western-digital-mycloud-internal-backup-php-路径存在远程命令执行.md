---
title: Western Digital MyCloud /internal_backup.php 路径存在远程命令执行
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Western Digital MyCloud
published: '2023-03-27 17:40:50'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dmqXdaaSuCgDQy8Y8IQxNYGtYW7jjP-vJ0koO8_RcG6CyM2y3lr6SfKfzocToJ2KVh79YQydOsPZ1gvnGk9Ro9WfDfTTp7aZuEo-neVwfbPK5GOuw94vjlkbRb2F_zI3O7Wl1A
references:
- https://mrxn.net/jswz/west-nas-internal_backup-rce.html
- https://wiki.exploitee.rs/index.php/Western_Digital_MyCloud
- https://fortiguard.fortinet.com/encyclopedia/ips/43936
- https://www.bleepingcomputer.com/news/security/critical-wd-my-cloud-bug-allows-remote-command-injection/
- https://nvd.nist.gov/vuln/detail/CVE-2025-30247
- https://www.westerndigital.com/support/product-security/wdc-25006-western-digital-my-cloud-os-5-firmware-5-31-108
- https://blog.stackademic.com/unclouding-the-risk-cve-2025-30247-and-the-hidden-command-injection-in-wd-my-cloud-nas-478280086df4
---

# Western Digital MyCloud /internal_backup.php 路径存在远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dmqXdaaSuCgDQy8Y8IQxNYGtYW7jjP-vJ0koO8_RcG6CyM2y3lr6SfKfzocToJ2KVh79YQydOsPZ1gvnGk9Ro9WfDfTTp7aZuEo-neVwfbPK5GOuw94vjlkbRb2F_zI3O7Wl1A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Western Digital MyCloud
- **收录日期**：2023-03-27 17:40:50
- **PoC 状态**：Not yet public

## 描述

Western Digital MyCloud是个人云存储设备，将存储设备连接到现有的网络上来提供数据和文件服务 Western Digital My Cloud的/web/backups/internal_backup.php文件backup_type参数存在命令注入漏洞，可使攻击者获取设备的管理员权限，攻陷设备。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/west-nas-internal_backup-rce.html
- https://wiki.exploitee.rs/index.php/Western_Digital_MyCloud
- https://fortiguard.fortinet.com/encyclopedia/ips/43936
- https://www.bleepingcomputer.com/news/security/critical-wd-my-cloud-bug-allows-remote-command-injection/
- https://nvd.nist.gov/vuln/detail/CVE-2025-30247
- https://www.westerndigital.com/support/product-security/wdc-25006-western-digital-my-cloud-os-5-firmware-5-31-108
- https://blog.stackademic.com/unclouding-the-risk-cve-2025-30247-and-the-hidden-command-injection-in-wd-my-cloud-nas-478280086df4
