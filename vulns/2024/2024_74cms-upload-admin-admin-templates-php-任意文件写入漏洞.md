---
title: 74cms /upload/admin/admin_templates.php 任意文件写入漏洞
cve: ''
severity: 严重
type: 文件写入
vendor: 74cms
product: 74cms
published: '2024-01-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/of3e0fNPArWRxNaGpiJ5z5Lu3oF6pPsMrlmfGWkd4kidJaraerQpJYGQL9Bt03j4Mte-esWywHdfwwrs6Fg3MHw4YhHPTVr_D-qKRyKJUZC1W1MQr-A
references:
- https://www.cnblogs.com/qianxiao996/p/13574615.html
- https://foxgrin.github.io/posts/5451/
- https://www.cnblogs.com/vivovox/p/14295465.html
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2011-03071
- https://comwrg.github.io/1000php/bugs/wooyun-2011-03071.html
---

# 74cms /upload/admin/admin_templates.php 任意文件写入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/of3e0fNPArWRxNaGpiJ5z5Lu3oF6pPsMrlmfGWkd4kidJaraerQpJYGQL9Bt03j4Mte-esWywHdfwwrs6Fg3MHw4YhHPTVr_D-qKRyKJUZC1W1MQr-A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件写入
- **影响产品**：74cms
- **收录日期**：2024-01-04
- **PoC 状态**：Not yet public

## 描述

在74CMS 3.0的/upload/admin/admin_templates.php处存在生成文件到本地的功能，可以将shell文件写入服务器，可能导致服务器沦陷

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/qianxiao996/p/13574615.html
- https://foxgrin.github.io/posts/5451/
- https://www.cnblogs.com/vivovox/p/14295465.html
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2011-03071
- https://comwrg.github.io/1000php/bugs/wooyun-2011-03071.html
