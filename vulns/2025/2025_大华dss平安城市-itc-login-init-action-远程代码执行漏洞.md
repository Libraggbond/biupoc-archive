---
title: 大华DSS平安城市 /itc/login_init.action 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: 大华
product: 大华DSS
published: '2025-01-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/l5lIfQsFR_QlRw__w6aL2Olv6K_oYCemTU0JpzmKAbnKCwBO02cjH1dxTr23BjMxjLPrXd-i7VuKlDlpLHn7Hy_cKy6kgyHFjnHfw5CGaCWpjCFLY4DOin0ByS4OJA4w
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8EDSS%E5%9F%8E%E5%B8%82%E5%AE%89%E9%98%B2%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0login_init.action%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8Struct2-045%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/91aa3f01-62f7-44c2-b4cf-8fd5ab0f5b78
- https://ddpoc.com/DVB-2025-8706.html
- https://cn-sec.com/archives/2830038.html
- https://www.ddpoc.com/DVB-2021-2578.html
- https://github.com/emadshanab/goby-poc/blob/main/Dahua-DSS-RCE-(CNVD-2017-08805).json
---

# 大华DSS平安城市 /itc/login_init.action 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/l5lIfQsFR_QlRw__w6aL2Olv6K_oYCemTU0JpzmKAbnKCwBO02cjH1dxTr23BjMxjLPrXd-i7VuKlDlpLHn7Hy_cKy6kgyHFjnHfw5CGaCWpjCFLY4DOin0ByS4OJA4w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：大华DSS
- **收录日期**：2025-01-20
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8EDSS%E5%9F%8E%E5%B8%82%E5%AE%89%E9%98%B2%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0login_init.action%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8Struct2-045%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/91aa3f01-62f7-44c2-b4cf-8fd5ab0f5b78
- https://ddpoc.com/DVB-2025-8706.html
- https://cn-sec.com/archives/2830038.html
- https://www.ddpoc.com/DVB-2021-2578.html
- https://github.com/emadshanab/goby-poc/blob/main/Dahua-DSS-RCE-(CNVD-2017-08805).json
