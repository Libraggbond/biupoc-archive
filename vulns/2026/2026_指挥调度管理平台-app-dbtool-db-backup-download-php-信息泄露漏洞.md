---
title: 指挥调度管理平台 /app/dbtool/db_backup_download.php 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: ''
product: 指挥调度管理平台
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Hyi9F07xPeBV7szL31SgLqTNlM-zCir2isiffnXKwt_iosMs6ZrfFR_VASHVI4iFuzSQpt4LEDKAbjS1KDVmAnceb4A8K1qRBErGeDsvIafHpDNoQIYnHeokCNpHtKiivsZuLpHQSeZn
references:
- http://zone.ci/secarticles/wx/516926.html
- https://cn-sec.com/archives/tag/%E6%8C%87%E6%8C%A5%E8%B0%83%E5%BA%A6%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0
- https://cn-sec.com/archives/2413742.html
- https://www.gm7.org/archives/77146
---

# 指挥调度管理平台 /app/dbtool/db_backup_download.php 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Hyi9F07xPeBV7szL31SgLqTNlM-zCir2isiffnXKwt_iosMs6ZrfFR_VASHVI4iFuzSQpt4LEDKAbjS1KDVmAnceb4A8K1qRBErGeDsvIafHpDNoQIYnHeokCNpHtKiivsZuLpHQSeZn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：指挥调度管理平台
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

指挥调度管理平台是企业级通信调度系统，提供语音通信、应急指挥、资源调度等核心功能，广泛应用于公共安全、交通运输、能源调度等领域。该平台 /app/dbtool/db_backup_download.php 接口存在信息泄露漏洞，攻击者可下载 MySQL 数据库备份文件，获取敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://zone.ci/secarticles/wx/516926.html
- https://cn-sec.com/archives/tag/%E6%8C%87%E6%8C%A5%E8%B0%83%E5%BA%A6%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0
- https://cn-sec.com/archives/2413742.html
- https://www.gm7.org/archives/77146
