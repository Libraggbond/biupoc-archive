---
title: SPIP /spip.php autosave 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: ''
product: ''
published: '2026-10-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CWA8JIkb7NzZG40cHUGewBNwc6DzEW3JT6Gjrva-S94aPIOhNP0Q8F-zwVq9M_ukG2r-dmvaCGj_9AYoXwRVtxjeNg
references:
- https://gobysec.net/updates#
---

# SPIP /spip.php autosave 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CWA8JIkb7NzZG40cHUGewBNwc6DzEW3JT6Gjrva-S94aPIOhNP0Q8F-zwVq9M_ukG2r-dmvaCGj_9AYoXwRVtxjeNg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **收录日期**：2026-10-26
- **PoC 状态**：Not yet public

## 描述

SPIP 是 SPIP 社区（spip.net）开发维护的开源内容管理系统（CMS），基于 PHP 构建，面向杂志、新闻与企业网站的协作发布场景，提供文章编辑、公开论坛、模板引擎、多语言与多用户工作流能力，广泛应用于法语区及欧洲的政府、媒体、教育与协会组织网站。SPIP 4.4.21 及之前版本的 /spip.php 存在代码执行漏洞，未授权攻击者可利用该漏洞在服务器端执行任意代码，进而完全控制目标 Web 服务器、窃取敏感数据或实施进一步横向移动。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
