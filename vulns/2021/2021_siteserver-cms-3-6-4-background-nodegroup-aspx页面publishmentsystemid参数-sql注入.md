---
title: siteserver CMS 3.6.4 background_nodeGroup.aspx页面PublishmentSystemID参数-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: SiteServer CMS
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4c6tX2Ku0Ptrp8lW0P3nVhdgYSZ1Kd_23KRqDCI1mcJgcTizwZd_nBm6a5a6i2piyyFiB3syHv6sebiZkSkHtEh1-0qBY0xtntGbeJ9k_ZKYR4VrdH3CRyKslcZcz43AZW1iB9C-tk6Wd_ljdNSb
references:
- https://www.ddpoc.com/DVB-2021-1456.html
---

# siteserver CMS 3.6.4 background_nodeGroup.aspx页面PublishmentSystemID参数-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4c6tX2Ku0Ptrp8lW0P3nVhdgYSZ1Kd_23KRqDCI1mcJgcTizwZd_nBm6a5a6i2piyyFiB3syHv6sebiZkSkHtEh1-0qBY0xtntGbeJ9k_ZKYR4VrdH3CRyKslcZcz43AZW1iB9C-tk6Wd_ljdNSb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：SiteServer CMS
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

SiteServer CMS是中国最强大的企业级开源CMS内容管理系统和网站群系统,能够以最低的成本、最少的人力投入在最短的时间内架设一个功能齐全、性能优异、规模庞大的网站。siteserver系统3.6.4版本background_nodeGroup.aspx文件PublishmentSystemID参数sql注入，会导致黑客可以直接执行SQL语句，可能造成数据泄露，甚至服务器被入侵。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1456.html
