---
title: 企业标准化管理系统ZdInfoHandler接口存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: ''
published: '2026-10-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8VlhIyOLUgCOce1U5aeavSAMd7cv3NwVY37iKKlObH3NKjtsXi9ecZwTxEsf39AgvC3nVfIUvTnuL-hgcvDCmJ_9mET4vq39xw1bP3yzIv8Ke_UJErxHBUWNKgHDMg
references:
- https://www.ddpoc.com/DVB-2026-11822.html
---

# 企业标准化管理系统ZdInfoHandler接口存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8VlhIyOLUgCOce1U5aeavSAMd7cv3NwVY37iKKlObH3NKjtsXi9ecZwTxEsf39AgvC3nVfIUvTnuL-hgcvDCmJ_9mET4vq39xw1bP3yzIv8Ke_UJErxHBUWNKgHDMg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **收录日期**：2026-10-12
- **PoC 状态**：Not yet public

## 描述

润申企业标准化管理系统为润申标准化技术服务（上海）有限公司开发运营。/PDCA/ashx/ZdInfoHandler.ashx?action=deleteBind接口 fileid 参数未做输入过滤，参数直接拼接至 MSSQL删除语句，存在 SQL 注入漏洞。攻击者无需身份认证就可以执行任意 SQL 查询，读取数据库版本、业务敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11822.html
