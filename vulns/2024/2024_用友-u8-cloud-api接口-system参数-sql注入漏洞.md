---
title: 用友 U8 Cloud API接口 System参数 SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2024-03-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ohbJumBfr5OdgcnGQc1hpN1VouavnNOXXFC562c_twzYYnkPEe2OrR1Fr__5VRFD_-w1Trq872cv-m2xwrWv6B7PaJbyuMvEZeiUrpkUDAq5
references:
- https://blog.csdn.net/wan___she__pi/article/details/138067455
- https://cn-sec.com/archives/2676212.html
- https://blog.csdn.net/qq_36618918/article/details/137913919
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://www.ufida168.com/case_detail/2981.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uapbd.refdef.query%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3371215.html
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 用友 U8 Cloud API接口 System参数 SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ohbJumBfr5OdgcnGQc1hpN1VouavnNOXXFC562c_twzYYnkPEe2OrR1Fr__5VRFD_-w1Trq872cv-m2xwrWv6B7PaJbyuMvEZeiUrpkUDAq5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-03-27
- **PoC 状态**：Not yet public

## 描述

用友U8cloud系统API接口存在SQL注入漏洞，攻击者未经授权可以访问数据库中的数据，从而盗取用户数据，造成用户信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/wan___she__pi/article/details/138067455
- https://cn-sec.com/archives/2676212.html
- https://blog.csdn.net/qq_36618918/article/details/137913919
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://www.ufida168.com/case_detail/2981.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uapbd.refdef.query%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3371215.html
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
