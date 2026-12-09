---
title: 安科瑞智能环保云平台 GetDates存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 安科瑞智能环保云平台
published: '2026-01-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/e96icgInTcphvEMMdZL9PgWACFosFlXPaVflMqfx5on0BoNYhmeaBFy_TUK0OTh5hswy_NswWEfzWe2wZ-jr5wlWTCV-puiVAbqKe22Ntxt5LQeEMw4y
references:
- https://mrxn.net/jswz/acreldny-GetEnterpriseInfoMapByDate-GetDates-sqli.html
- https://www.gm7.org/archives/20022
- https://zone.ci/secarticles/wx/474869.html
- https://www.ddpoc.com/DVB-2026-10665.html
- https://cn-sec.com/archives/4847936.html
- https://wiki.shikangsi.com/list/wiki/
- https://github.com/adysec/POC/blob/main/wpoc/%E5%AE%89%E7%A7%91%E7%91%9E/%E5%AE%89%E7%A7%91%E7%91%9E%E7%8E%AF%E4%BF%9D%E7%94%A8%E7%94%B5%E7%9B%91%E7%AE%A1%E4%BA%91%E5%B9%B3%E5%8F%B0etEnterpriseInfoY%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3528523.html
---

# 安科瑞智能环保云平台 GetDates存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/e96icgInTcphvEMMdZL9PgWACFosFlXPaVflMqfx5on0BoNYhmeaBFy_TUK0OTh5hswy_NswWEfzWe2wZ-jr5wlWTCV-puiVAbqKe22Ntxt5LQeEMw4y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：安科瑞智能环保云平台
- **收录日期**：2026-01-15
- **PoC 状态**：Not yet public

## 描述

安科瑞智能环保云平台 GetDates存在SQL注入漏洞，攻击者可以利用该漏洞获取数据库敏感信息，进而控制整个系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/acreldny-GetEnterpriseInfoMapByDate-GetDates-sqli.html
- https://www.gm7.org/archives/20022
- https://zone.ci/secarticles/wx/474869.html
- https://www.ddpoc.com/DVB-2026-10665.html
- https://cn-sec.com/archives/4847936.html
- https://wiki.shikangsi.com/list/wiki/
- https://github.com/adysec/POC/blob/main/wpoc/%E5%AE%89%E7%A7%91%E7%91%9E/%E5%AE%89%E7%A7%91%E7%91%9E%E7%8E%AF%E4%BF%9D%E7%94%A8%E7%94%B5%E7%9B%91%E7%AE%A1%E4%BA%91%E5%B9%B3%E5%8F%B0etEnterpriseInfoY%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3528523.html
