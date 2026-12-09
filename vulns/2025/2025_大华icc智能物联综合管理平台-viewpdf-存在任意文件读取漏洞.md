---
title: 大华ICC智能物联综合管理平台 viewPDF 存在任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: 大华
product: 大华ICC智能物联综合管理平台
published: '2025-11-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EeyoDNVeWWhAQOknhkvJNRU50WSvu3xse7vwXZw_YtSh7dgb8qN6uliFkdlsH7-C36_RVYml0GpvDChb9AKfGlUo9Z2xWqYt9r_NbxAH5ecoXYFw0LeoUPmbSmqehLwVhNXX7wqP6dNY
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8EICC%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0viewPDF%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://github.com/zan8in/pocwiki/blob/main/%E5%A4%A7%E5%8D%8E%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94ICC%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0readpic%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/iot/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%20ICC%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20readPic%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/2224632.html
- https://www.ddpoc.com/DVB-2023-5368.html
- https://cn-sec.com/archives/2187864.html
---

# 大华ICC智能物联综合管理平台 viewPDF 存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EeyoDNVeWWhAQOknhkvJNRU50WSvu3xse7vwXZw_YtSh7dgb8qN6uliFkdlsH7-C36_RVYml0GpvDChb9AKfGlUo9Z2xWqYt9r_NbxAH5ecoXYFw0LeoUPmbSmqehLwVhNXX7wqP6dNY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：大华ICC智能物联综合管理平台
- **收录日期**：2025-11-24
- **PoC 状态**：Not yet public

## 描述

浙江大华技术股份有限公司研发的“大华智能物联综合管理平台”（产品型号如DH‑ICC‑B8900‑U‑PRO）是一款融合视频监控、物联网设备接入与统一运维管理的全场景智慧物联平台。大华ICC智能物联综合管理平台viewPDF 文件存在读取漏洞，攻击者可读取敏感配置文件信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8EICC%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0viewPDF%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://github.com/zan8in/pocwiki/blob/main/%E5%A4%A7%E5%8D%8E%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94ICC%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0readpic%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/iot/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%20ICC%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20readPic%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/2224632.html
- https://www.ddpoc.com/DVB-2023-5368.html
- https://cn-sec.com/archives/2187864.html
