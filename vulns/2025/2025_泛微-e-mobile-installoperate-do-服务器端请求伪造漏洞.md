---
title: 泛微 E-Mobile /installOperate.do 服务器端请求伪造漏洞
cve: ''
severity: 高危
type: 服务器端请求伪造
vendor: 泛微
product: 泛微E-Mobile
published: '2025-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/D0PHfy5jBjQyBSW_HuS2XNW28cJYJ9V2OBQLEn7QRWNnrlT6Kwmr0nGvyYZ63ybIowVPB6a95h5QASn-t8nlsHy0OcYeEbDjOsLueUyTNEW4EJdfB7GQa_wwNro
references:
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Mobile%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3installOperate.do%E5%AD%98%E5%9C%A8SSRF%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3006038.html
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/weaver/emobile/emobile-installOperate-ssrf.yaml
- https://ddpoc.com/DVB-2024-7440.html
- https://cn-sec.com/archives/2994982.html
- https://www.weaver.com.cn/cs/mobileDownload.html
- https://ddpoc.com/DVB-2024-7612.html
- https://cn-sec.com/archives/3014611.html
- https://wiki.shikangsi.com/profile/440/?page=7
---

# 泛微 E-Mobile /installOperate.do 服务器端请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/D0PHfy5jBjQyBSW_HuS2XNW28cJYJ9V2OBQLEn7QRWNnrlT6Kwmr0nGvyYZ63ybIowVPB6a95h5QASn-t8nlsHy0OcYeEbDjOsLueUyTNEW4EJdfB7GQa_wwNro) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：服务器端请求伪造
- **影响产品**：泛微E-Mobile
- **收录日期**：2025-08-22
- **PoC 状态**：Not yet public

## 描述

泛微E-Mobile是一个专注于协同管理软件领域的公司，成立于2001年，总部位于上海。泛微OA致力于帮助组织构建统一的数字化运营平台，提供包括e-cology、e-office、etems、e-nation等在内的产品系列，覆盖大中型企业和中小型企业的需求，以及一体化的移动办公云OA平台。其接口installOperate.do存在SSRF漏洞，攻击者可通过该漏洞读取系统信息和探测内网信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20240918/blob/main/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Mobile%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3installOperate.do%E5%AD%98%E5%9C%A8SSRF%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3006038.html
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/weaver/emobile/emobile-installOperate-ssrf.yaml
- https://ddpoc.com/DVB-2024-7440.html
- https://cn-sec.com/archives/2994982.html
- https://www.weaver.com.cn/cs/mobileDownload.html
- https://ddpoc.com/DVB-2024-7612.html
- https://cn-sec.com/archives/3014611.html
- https://wiki.shikangsi.com/profile/440/?page=7
