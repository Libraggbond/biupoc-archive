---
title: 大华智能物联综合管理平台 /evo-apigw/evo-cirs/file/download 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 大华
product: 大华智能物联综合管理平台
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1Z3gbL2gtz2O8Aw7EJw9oKn4K0jIqlUgzziDL455M2tOCZZAKbir--48kZrXjUJYMdU_mteg3XDQ7YRa7IxUJjQ2wN4wipIpV-_bUny5aL4p4MeQEskIq-IL8KNVhBsgxnwBD0JlNdpxJaCYtlSJYc0L8PY
references:
- https://cn-sec.com/archives/4940000.html
- https://zone.ci/secarticles/wx/488661.html
- https://www.gm7.org/archives/33735
- https://peiqi.wgpsec.org/wiki/iot/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%20ICC%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20readPic%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://github.com/zan8in/pocwiki/blob/main/%E5%A4%A7%E5%8D%8E%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94ICC%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0readpic%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2224632.html
---

# 大华智能物联综合管理平台 /evo-apigw/evo-cirs/file/download 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1Z3gbL2gtz2O8Aw7EJw9oKn4K0jIqlUgzziDL455M2tOCZZAKbir--48kZrXjUJYMdU_mteg3XDQ7YRa7IxUJjQ2wN4wipIpV-_bUny5aL4p4MeQEskIq-IL8KNVhBsgxnwBD0JlNdpxJaCYtlSJYc0L8PY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：大华智能物联综合管理平台
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

大华智能物联综合管理平台是一款用于物联网设备管理的综合平台，提供设备接入、管理和数据处理等功能。该平台的 download 接口存在任意文件读取漏洞，攻击者可以通过构造恶意请求读取服务器上的任意文件，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4940000.html
- https://zone.ci/secarticles/wx/488661.html
- https://www.gm7.org/archives/33735
- https://peiqi.wgpsec.org/wiki/iot/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%20ICC%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20readPic%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://github.com/zan8in/pocwiki/blob/main/%E5%A4%A7%E5%8D%8E%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94ICC%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0readpic%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2224632.html
