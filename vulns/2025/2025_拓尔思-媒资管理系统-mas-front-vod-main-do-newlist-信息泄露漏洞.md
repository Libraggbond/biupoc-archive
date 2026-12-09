---
title: 拓尔思 媒资管理系统 /mas/front/vod/main.do newList 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露,两高一弱2025
vendor: ''
product: 拓尔思媒资管理系统
published: '2025-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/m1l09EdbCte9oxm_1W2ir8iuBEZ_ZCP9NgKHVXoO3IQSjjaGSXdkGV_xbWdbfP-NXFnT0PJ6avCohbvjdse73x0CZWAhgNbYQQUewGUFzKVvJb5bmrEYzPEFS2k_hgAs8XMSk9Z9AH2q
references:
- https://github.com/xinyisleep/pocscan/blob/main/%E6%8B%93%E5%B0%94%E6%80%9D%20%E5%AA%92%E8%B5%84%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9EDSO-06198.py
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E6%8B%93%E5%B0%94%E6%80%9D-TRS-testCommandExecutor.jsp-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
---

# 拓尔思 媒资管理系统 /mas/front/vod/main.do newList 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/m1l09EdbCte9oxm_1W2ir8iuBEZ_ZCP9NgKHVXoO3IQSjjaGSXdkGV_xbWdbfP-NXFnT0PJ6avCohbvjdse73x0CZWAhgNbYQQUewGUFzKVvJb5bmrEYzPEFS2k_hgAs8XMSk9Z9AH2q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露,两高一弱2025
- **影响产品**：拓尔思媒资管理系统
- **收录日期**：2025-08-22
- **PoC 状态**：Not yet public

## 描述

拓尔思媒资管理系统是一款集媒体资源管理功能于一体的管理系统。拓尔思媒资管理系统存在信息泄露漏洞，攻击者通过构造特殊URL地址，读取系统敏感信息，可能导致系统数据泄露和安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/xinyisleep/pocscan/blob/main/%E6%8B%93%E5%B0%94%E6%80%9D%20%E5%AA%92%E8%B5%84%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9EDSO-06198.py
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E6%8B%93%E5%B0%94%E6%80%9D-TRS-testCommandExecutor.jsp-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
