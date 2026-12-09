---
title: siteserver CMS 3.6.4 background_post.aspx页面UserName参数-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: SiteServer CMS
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/44pyW6lzw2POCLsjBPxWu-6DmoHXaiBdu34rmBjZ0hH6nIv34frBW_bnpz6Ac1_px3ntM1nUitTDBE-h5Tw60ipHTN3nDNB3l3WK2GT5627zcfSrAGrENE82pLvfNg84
references:
- https://www.ddpoc.com/DVB-2021-1453.html
---

# siteserver CMS 3.6.4 background_post.aspx页面UserName参数-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/44pyW6lzw2POCLsjBPxWu-6DmoHXaiBdu34rmBjZ0hH6nIv34frBW_bnpz6Ac1_px3ntM1nUitTDBE-h5Tw60ipHTN3nDNB3l3WK2GT5627zcfSrAGrENE82pLvfNg84) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：SiteServer CMS
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

SiteServer CMS是中国最强大的企业级开源CMS内容管理系统和网站群系统,能够以最低的成本、最少的人力投入在最短的时间内架设一个功能齐全、性能优异、规模庞大的网站。siteserver系统3.6.4版本background_post.aspx文件UserName参数sql注入，会导致黑客可以直接执行SQL语句，从而控制整个服务器：获取数据、修改数据、删除数据等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1453.html
