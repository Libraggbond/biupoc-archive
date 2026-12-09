---
title: 多客圈子论坛系统 /index.php/api/user/httPGet 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 多客圈子论坛系统
published: '2025-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/t6nwd5bxCqQ_BmC2V9mZ4xDBFuyrMhOF8MggY9evYR4i5d7eTLONIqJiyaSRkFA9z_5OyFfXwNv94cftD7VBsIkrHkUrFvKDTvd46ylpJh63hURyJJ3yoh9YWQcIEwnoLqg
references:
- https://github.com/Sec-Fork/POC-20241008/blob/main/%E5%A4%9A%E5%AE%A2%E5%9C%88%E5%AD%90%E8%AE%BA%E5%9D%9B%E7%B3%BB%E7%BB%9F/%E5%A4%9A%E5%AE%A2%E5%9C%88%E5%AD%90%E8%AE%BA%E5%9D%9B%E7%B3%BB%E7%BB%9FhttpGet%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0.md
- https://cn-sec.com/archives/2835955.html
- https://github.com/adysec/POC/blob/main/wpoc/%E5%A4%9A%E5%AE%A2%E5%9C%88%E5%AD%90%E8%AE%BA%E5%9D%9B%E7%B3%BB%E7%BB%9F/%E5%A4%9A%E5%AE%A2%E5%9C%88%E5%AD%90%E8%AE%BA%E5%9D%9B%E5%89%8D%E5%8F%B0SSRF%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2954845.html
- https://cn-sec.com/archives/2839508.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E5%A4%9A%E5%AE%A2%E5%9C%88%E5%AD%90%E8%AE%BA%E5%9D%9B%E7%B3%BB%E7%BB%9F/%E5%A4%9A%E5%AE%A2%E5%9C%88%E5%AD%90%E8%AE%BA%E5%9D%9B%E7%B3%BB%E7%BB%9FhttpGet%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0.md
---

# 多客圈子论坛系统 /index.php/api/user/httPGet 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t6nwd5bxCqQ_BmC2V9mZ4xDBFuyrMhOF8MggY9evYR4i5d7eTLONIqJiyaSRkFA9z_5OyFfXwNv94cftD7VBsIkrHkUrFvKDTvd46ylpJh63hURyJJ3yoh9YWQcIEwnoLqg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：多客圈子论坛系统
- **收录日期**：2025-11-21
- **PoC 状态**：Not yet public

## 描述

多客圈子论坛系统一款全开源支持免费商用的圈子社区论坛系统。多客圈子论坛系统的httpGet接口存在任意文件读取漏洞，攻击者可通过该漏洞读取系统重要文件（系统配置文件）等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20241008/blob/main/%E5%A4%9A%E5%AE%A2%E5%9C%88%E5%AD%90%E8%AE%BA%E5%9D%9B%E7%B3%BB%E7%BB%9F/%E5%A4%9A%E5%AE%A2%E5%9C%88%E5%AD%90%E8%AE%BA%E5%9D%9B%E7%B3%BB%E7%BB%9FhttpGet%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0.md
- https://cn-sec.com/archives/2835955.html
- https://github.com/adysec/POC/blob/main/wpoc/%E5%A4%9A%E5%AE%A2%E5%9C%88%E5%AD%90%E8%AE%BA%E5%9D%9B%E7%B3%BB%E7%BB%9F/%E5%A4%9A%E5%AE%A2%E5%9C%88%E5%AD%90%E8%AE%BA%E5%9D%9B%E5%89%8D%E5%8F%B0SSRF%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2954845.html
- https://cn-sec.com/archives/2839508.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E5%A4%9A%E5%AE%A2%E5%9C%88%E5%AD%90%E8%AE%BA%E5%9D%9B%E7%B3%BB%E7%BB%9F/%E5%A4%9A%E5%AE%A2%E5%9C%88%E5%AD%90%E8%AE%BA%E5%9D%9B%E7%B3%BB%E7%BB%9FhttpGet%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0.md
