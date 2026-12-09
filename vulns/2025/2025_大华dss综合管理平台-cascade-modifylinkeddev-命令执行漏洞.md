---
title: 大华DSS综合管理平台 cascade_modifyLinkedDev 命令执行漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 大华
product: 大华DSS综合管理平台
published: '2025-07-18 10:22:36'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aKG7a8dzWtzUr-ZQk6pXpRo6xc11wcggSJEG75-AUahL01E-BwJvaCVasSlAYH6YaBLkqX0cV824kNhY1UhQHvfPPAx9HNmWJP7cD3AXYtC21OmHTdjIh-GdqtCrQokjLw
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-00420
- https://github.com/bmth666/bmth_notes/blob/main/%E5%A4%A7%E5%8D%8E%E6%99%BA%E6%85%A7%E5%9B%AD%E5%8C%BA%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90(%E5%85%88%E7%9F%A5%E9%A6%96%E5%8F%91).md
- https://cloud.tencent.com/developer/article/2430509
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%E5%9F%8E%E5%B8%82%E5%AE%89%E9%98%B2%E7%9B%91%E6%8E%A7%E7%B3%BB%E7%BB%9F%E5%B9%B3%E5%8F%B0%E7%AE%A1%E7%90%86%E5%AD%98%E5%9C%A8user_edit.action%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://vuldb.com/vendor/dahua
- https://secalerts.co/vendor/dahua
---

# 大华DSS综合管理平台 cascade_modifyLinkedDev 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aKG7a8dzWtzUr-ZQk6pXpRo6xc11wcggSJEG75-AUahL01E-BwJvaCVasSlAYH6YaBLkqX0cV824kNhY1UhQHvfPPAx9HNmWJP7cD3AXYtC21OmHTdjIh-GdqtCrQokjLw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：大华DSS综合管理平台
- **收录日期**：2025-07-18 10:22:36
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2025-00420
- https://github.com/bmth666/bmth_notes/blob/main/%E5%A4%A7%E5%8D%8E%E6%99%BA%E6%85%A7%E5%9B%AD%E5%8C%BA%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90(%E5%85%88%E7%9F%A5%E9%A6%96%E5%8F%91).md
- https://cloud.tencent.com/developer/article/2430509
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%E5%9F%8E%E5%B8%82%E5%AE%89%E9%98%B2%E7%9B%91%E6%8E%A7%E7%B3%BB%E7%BB%9F%E5%B9%B3%E5%8F%B0%E7%AE%A1%E7%90%86%E5%AD%98%E5%9C%A8user_edit.action%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://vuldb.com/vendor/dahua
- https://secalerts.co/vendor/dahua
