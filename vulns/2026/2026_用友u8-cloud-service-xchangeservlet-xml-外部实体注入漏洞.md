---
title: 用友U8 Cloud /service/XChangeServlet XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入
vendor: 用友
product: 用友U8 Cloud
published: '2026-02-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kjyc-LgvpLae-BNPZtvCvGceyv08fImnNN6BqBPYz4obEX432jcwmvmvzInU9B6VtgDsNTLz8a4Lu8ueo8WbSfUck7b5AUJf43-TR7vne__XD5Jjj20Ss_1xccaFmQ
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9FXChangeServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-u8-cloud-xchangeservlet-xxe.yaml
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://www.ddpoc.com/DVB-2024-6989.html
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9FXChangeServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2416894.html
---

# 用友U8 Cloud /service/XChangeServlet XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kjyc-LgvpLae-BNPZtvCvGceyv08fImnNN6BqBPYz4obEX432jcwmvmvzInU9B6VtgDsNTLz8a4Lu8ueo8WbSfUck7b5AUJf43-TR7vne__XD5Jjj20Ss_1xccaFmQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2026-02-06
- **PoC 状态**：Not yet public

## 描述

用友U8Cloud的NCPortalServlet存在XXE漏洞，攻击者可以通过构造恶意的XML数据，利用外部实体注入（XXE）技术读取服务器上的敏感文件或执行其他未授权操作，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9FXChangeServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-u8-cloud-xchangeservlet-xxe.yaml
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://www.ddpoc.com/DVB-2024-6989.html
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9FXChangeServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2416894.html
