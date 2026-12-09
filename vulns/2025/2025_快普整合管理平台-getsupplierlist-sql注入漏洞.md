---
title: 快普整合管理平台 GetSupplierList SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 快普整合管理平台
published: '2025-08-06 11:12:35'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yKowWV7X-puuWKMPkVQOd_j98fVUwlP1eV1alSR88bzEi5WT9Su9AOAUial8OgN3BiC4QSIKLocEpchTYTl7E_ouWDxk78YJ0pVdNbRNxbu0Aks
references:
- https://mrxn.net/jswz/kuaipu-WebService-wsAutoComplete.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-27112
- https://www.sxxdckj.com/cms/a/xia-men-kuai-pu-xin-xi-ji-shu-you-xian-gong-si-kuai-pu-M8-zheng-he-guan-li-ping-tai-cun-zai-SQL-zhu-ru-lou-dong.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-19590
- https://www.ddpoc.com/DVB-2022-3820.html
---

# 快普整合管理平台 GetSupplierList SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yKowWV7X-puuWKMPkVQOd_j98fVUwlP1eV1alSR88bzEi5WT9Su9AOAUial8OgN3BiC4QSIKLocEpchTYTl7E_ouWDxk78YJ0pVdNbRNxbu0Aks) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：快普整合管理平台
- **收录日期**：2025-08-06 11:12:35
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/kuaipu-WebService-wsAutoComplete.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-27112
- https://www.sxxdckj.com/cms/a/xia-men-kuai-pu-xin-xi-ji-shu-you-xian-gong-si-kuai-pu-M8-zheng-he-guan-li-ping-tai-cun-zai-SQL-zhu-ru-lou-dong.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-19590
- https://www.ddpoc.com/DVB-2022-3820.html
