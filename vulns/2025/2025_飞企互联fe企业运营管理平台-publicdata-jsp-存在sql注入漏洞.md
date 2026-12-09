---
title: 飞企互联FE企业运营管理平台 publicData.jsp 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 飞企互联
product: 飞企互联FE企业运营管理平台
published: '2025-07-14 17:04:36'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aIdIn1Ry8akscqsYLGDnKfjB92HV2Bt8MIA9EDA5tZwdGmM-cEwBcpFs4f7EcaV6VLKZmMgxB3DuZdhYe9exDU4gSrcLSmlY4frPeVvVGWWw1P_oWEliq-qX7FzAN4tK7vH57so4
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94-FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0publicData.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://gitee.com/yutons/POC/blob/main/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94-FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0publicData.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2461242.html
- https://blog.csdn.net/qq_44905116/article/details/135673186
- https://wiki.shikangsi.com/list/wiki/?page=72
---

# 飞企互联FE企业运营管理平台 publicData.jsp 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aIdIn1Ry8akscqsYLGDnKfjB92HV2Bt8MIA9EDA5tZwdGmM-cEwBcpFs4f7EcaV6VLKZmMgxB3DuZdhYe9exDU4gSrcLSmlY4frPeVvVGWWw1P_oWEliq-qX7FzAN4tK7vH57so4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：飞企互联FE企业运营管理平台
- **收录日期**：2025-07-14 17:04:36
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94-FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0publicData.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://gitee.com/yutons/POC/blob/main/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94-FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0publicData.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2461242.html
- https://blog.csdn.net/qq_44905116/article/details/135673186
- https://wiki.shikangsi.com/list/wiki/?page=72
