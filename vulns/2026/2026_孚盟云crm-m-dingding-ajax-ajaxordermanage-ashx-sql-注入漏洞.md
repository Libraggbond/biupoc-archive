---
title: 孚盟云CRM /m/Dingding/Ajax/AjaxOrderManage.ashx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 孚盟云
product: 孚盟云CRM
published: '2026-01-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mXMVOzTi-3iybxgrIx-Bnhb6hf3o-3OoA01squ2I0KrA1g06Yf7q6zEvcU4zCm__CODFzKSJfp2GESUanNZAs2mf9CIKaNWlX0Nr4upi9oKkW2b8FaNrIA
references:
- https://mrxn.net/jswz/fumacrm-Dingding-Ajax-AjaxOrderManage-sqli.html
- https://blog.csdn.net/qq_41904294/article/details/135708887
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AD%9A%E7%9B%9F%E4%BA%91/%E5%AD%9A%E7%9B%9F%E4%BA%91%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ajaxsenddingdingmessage%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E5%AD%9A%E7%9B%9F%E4%BA%91-AjaxMethod.ashx-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/tag/SQL%E6%B3%A8%E5%85%A5/page/2
- https://www.gm7.org/archives/33957
- https://mrxn.net/jswz/page/5
---

# 孚盟云CRM /m/Dingding/Ajax/AjaxOrderManage.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mXMVOzTi-3iybxgrIx-Bnhb6hf3o-3OoA01squ2I0KrA1g06Yf7q6zEvcU4zCm__CODFzKSJfp2GESUanNZAs2mf9CIKaNWlX0Nr4upi9oKkW2b8FaNrIA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：孚盟云CRM
- **收录日期**：2026-01-23
- **PoC 状态**：Not yet public

## 描述

孚盟云 CRM 系统中，/m/Dingding/Ajax/AjaxOrderManage.ashx 接口的 getsalesfunnel 方法存在 SQL 注入漏洞，该接口在处理用户传入参数时未进行有效的过滤和参数化处理，攻击者可构造恶意 SQL 语句注入后台数据库查询，从而在未授权的情况下获取数据库中的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-Dingding-Ajax-AjaxOrderManage-sqli.html
- https://blog.csdn.net/qq_41904294/article/details/135708887
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AD%9A%E7%9B%9F%E4%BA%91/%E5%AD%9A%E7%9B%9F%E4%BA%91%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ajaxsenddingdingmessage%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E5%AD%9A%E7%9B%9F%E4%BA%91-AjaxMethod.ashx-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/tag/SQL%E6%B3%A8%E5%85%A5/page/2
- https://www.gm7.org/archives/33957
- https://mrxn.net/jswz/page/5
