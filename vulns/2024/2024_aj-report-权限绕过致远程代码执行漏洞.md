---
title: AJ-Report 权限绕过致远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: AJ Report
published: '2024-08-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aX6ZOnxBo3QE6Q8lWC7v4BoBxcOcvTYm3Zfj8_FMYgC-09Lgssszi8EmPy0S3UkMvV1tpxtry67Iz1PgfziLQ06EcYD8EZ-xk8lSbA
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/AJ-Report-%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E4%B8%8E%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-2024-15077.md
- https://blog.csdn.net/weixin_57443487/article/details/141281559
- https://www.cnblogs.com/Rainy-Day/p/18220776
- https://cloud.tencent.com/developer/article/2419692
- https://github.com/adysec/POC/blob/main/wpoc/AJ-Report/AJ-Report%E5%BC%80%E6%BA%90%E6%95%B0%E6%8D%AE%E5%A4%A7%E5%B1%8F%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/congyou/p/19007752
- https://vulncheck.com/advisories/aj-report-swagger
- https://cn-sec.com/archives/2773446.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-7314
- https://github.com/yuebusao/AJ-REPORT-EXPLOIT
- https://cloud.tencent.com/developer/article/2450759
- https://github.com/advisories/GHSA-29j3-7mhp-wmwm
---

# AJ-Report 权限绕过致远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aX6ZOnxBo3QE6Q8lWC7v4BoBxcOcvTYm3Zfj8_FMYgC-09Lgssszi8EmPy0S3UkMvV1tpxtry67Iz1PgfziLQ06EcYD8EZ-xk8lSbA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：AJ Report
- **收录日期**：2024-08-04
- **PoC 状态**：Not yet public

## 描述

AJ-Report是anji-plus开源的一个可视化设计工具。 AJ-Report 1.4.1之前版本存在安全漏洞，该漏洞源于远程未经身份验证的攻击者可以将swagger-ui附加到HTTP请求中以绕过身份验证并在受害服务器上执行任意Java。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/AJ-Report-%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E4%B8%8E%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-2024-15077.md
- https://blog.csdn.net/weixin_57443487/article/details/141281559
- https://www.cnblogs.com/Rainy-Day/p/18220776
- https://cloud.tencent.com/developer/article/2419692
- https://github.com/adysec/POC/blob/main/wpoc/AJ-Report/AJ-Report%E5%BC%80%E6%BA%90%E6%95%B0%E6%8D%AE%E5%A4%A7%E5%B1%8F%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/congyou/p/19007752
- https://vulncheck.com/advisories/aj-report-swagger
- https://cn-sec.com/archives/2773446.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-7314
- https://github.com/yuebusao/AJ-REPORT-EXPLOIT
- https://cloud.tencent.com/developer/article/2450759
- https://github.com/advisories/GHSA-29j3-7mhp-wmwm
