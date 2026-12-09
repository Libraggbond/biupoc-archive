---
title: 通达OA /interface/ugo.php SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,两高一弱
vendor: 通达
product: 通达OA
published: '2024-08-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9e1mBVstMOyUnSBnbsaFfxbKtzGATL3dzJeo3D_g3NJHX4futgHGw0wKk9GwsLMvm7ISAYhViqI46bpOIwWAEWEWcaDX08s
references:
- https://gobysec.net/updates#TongDa
---

# 通达OA /interface/ugo.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9e1mBVstMOyUnSBnbsaFfxbKtzGATL3dzJeo3D_g3NJHX4futgHGw0wKk9GwsLMvm7ISAYhViqI46bpOIwWAEWEWcaDX08s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,两高一弱
- **影响产品**：通达OA
- **收录日期**：2024-08-09
- **PoC 状态**：Not yet public

## 描述

通达OA（Office Anywhere网络智能办公系统）是由北京通达信科科技有限公司自主研发的协同办公自动化软件，是与中国企业管理实践相结合形成的综合管理办公平台。通达OA ugo.php 接口存在一个 SQL 注入漏洞，通过这个漏洞可以查看、修改甚至删除数据库中的数据，威胁系统的安全性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#TongDa
