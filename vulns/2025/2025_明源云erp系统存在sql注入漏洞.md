---
title: 明源云ERP系统存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 明源云
product: 明源云ERP系统
published: '2025-07-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UBoH7hL5CmUj6mIV1_JteyluCmJk-8ZWWsAIA5b8yb2-IP__dAUU5QBeEvlwdoXL18cZXAnx9DkDkmE4VdKxbNGl
references:
- https://github.com/plbplbp/loudong001/blob/main/%E6%98%8E%E6%BA%90%E4%BA%91/%E6%98%8E%E6%BA%90%E4%BA%91ERP%E6%8E%A5%E5%8F%A3VisitorWeb_XMLHTTP.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.yingjikeji.cn/sys-nd/668.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%98%8E%E6%BA%90%E4%BA%91/%E6%98%8E%E6%BA%90%E5%9C%B0%E4%BA%A7ERP%E6%8E%A5%E5%8F%A3Service.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-24721
- https://blog.csdn.net/jd_cx/article/details/148267246
- https://cn-sec.com/archives/2662871.html
- https://www.ddpoc.com/DVB-2023-5280.html
- https://avd.aliyun.com/detail?id=AVD-2025-2358
- https://github.com/ibaiw/2023Hvv/blob/main/%E6%98%8E%E6%BA%90ERP%E5%AD%98%E5%9C%A8SQL%E6%97%B6%E9%97%B4%E7%9B%B2%E6%B3%A8.md
- https://www.secevery.com/toBugInfo?id=1868610744797151233
- https://www.cnblogs.com/0day-li/p/19007085
- https://cn-sec.com/archives/tag/%E6%98%8E%E6%BA%90%E4%BA%91erp
---

# 明源云ERP系统存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UBoH7hL5CmUj6mIV1_JteyluCmJk-8ZWWsAIA5b8yb2-IP__dAUU5QBeEvlwdoXL18cZXAnx9DkDkmE4VdKxbNGl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：明源云ERP系统
- **收录日期**：2025-07-31
- **PoC 状态**：Not yet public

## 描述

明源云ERP系统存在SQL注入漏洞，攻击者可以利用该漏洞获取数据库敏感信息，进而控制整个系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/plbplbp/loudong001/blob/main/%E6%98%8E%E6%BA%90%E4%BA%91/%E6%98%8E%E6%BA%90%E4%BA%91ERP%E6%8E%A5%E5%8F%A3VisitorWeb_XMLHTTP.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.yingjikeji.cn/sys-nd/668.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%98%8E%E6%BA%90%E4%BA%91/%E6%98%8E%E6%BA%90%E5%9C%B0%E4%BA%A7ERP%E6%8E%A5%E5%8F%A3Service.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-24721
- https://blog.csdn.net/jd_cx/article/details/148267246
- https://cn-sec.com/archives/2662871.html
- https://www.ddpoc.com/DVB-2023-5280.html
- https://avd.aliyun.com/detail?id=AVD-2025-2358
- https://github.com/ibaiw/2023Hvv/blob/main/%E6%98%8E%E6%BA%90ERP%E5%AD%98%E5%9C%A8SQL%E6%97%B6%E9%97%B4%E7%9B%B2%E6%B3%A8.md
- https://www.secevery.com/toBugInfo?id=1868610744797151233
- https://www.cnblogs.com/0day-li/p/19007085
- https://cn-sec.com/archives/tag/%E6%98%8E%E6%BA%90%E4%BA%91erp
