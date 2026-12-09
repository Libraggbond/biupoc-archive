---
title: 大华DSS综合管理平台 group_saveGroup 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 大华
product: 大华DSS综合管理平台
published: '2024-08-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zjV5o9PL_qSBN6bb_6rhSFvSrXT2MnxjNrC6SyVCzWjTVprlZU-AIHpQPHdfefrIKE4AdTXChsib8meUmH_EbaTVP3E-z7d554sxixWxw-iPlrkSKzbcYE_IKys
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8EDSS%E7%B3%BB%E7%BB%9Fgroup_saveGroup%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/wan___she__pi/article/details/137080115
- https://47.114.112.33/DVB-2024-7955.html
- https://cn-sec.com/archives/3082461.html
- https://cn-sec.com/archives/3094504.html
- https://www.scribd.com/document/870380103/2025-Attack-Defense-Vulnerability-List
---

# 大华DSS综合管理平台 group_saveGroup 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zjV5o9PL_qSBN6bb_6rhSFvSrXT2MnxjNrC6SyVCzWjTVprlZU-AIHpQPHdfefrIKE4AdTXChsib8meUmH_EbaTVP3E-z7d554sxixWxw-iPlrkSKzbcYE_IKys) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：大华DSS综合管理平台
- **收录日期**：2024-08-12
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8EDSS%E7%B3%BB%E7%BB%9Fgroup_saveGroup%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/wan___she__pi/article/details/137080115
- https://47.114.112.33/DVB-2024-7955.html
- https://cn-sec.com/archives/3082461.html
- https://cn-sec.com/archives/3094504.html
- https://www.scribd.com/document/870380103/2025-Attack-Defense-Vulnerability-List
