---
title: fledrCMS 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: ''
product: fledrCMS
published: '2018-08-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Xk9GDOSduio2B16j96NFXiJomjnk2_MPNVvnttLiQvF9k1y-QMSDUR0_OktH3r-NMY4sCDVpe4rBBsyT
references:
- https://stack.chaitin.com/vuldb/detail/586ad612-d033-4002-a77e-3d15013836dd
---

# fledrCMS 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Xk9GDOSduio2B16j96NFXiJomjnk2_MPNVvnttLiQvF9k1y-QMSDUR0_OktH3r-NMY4sCDVpe4rBBsyT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：fledrCMS
- **收录日期**：2018-08-26
- **PoC 状态**：Not yet public

## 描述

fledrCMS是一套基于PHP的轻量级、响应式内容管理系统（CMS）。 fledrCMS 2014-02-03及之前版本中存在跨站请求伪造漏洞。远程攻击者可借助index.php?p=done&savedata=1 URL利用该漏洞修改管理员密码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/586ad612-d033-4002-a77e-3d15013836dd
