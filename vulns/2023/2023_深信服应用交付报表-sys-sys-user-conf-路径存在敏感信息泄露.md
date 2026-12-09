---
title: 深信服应用交付报表 /sys/sys_user.conf 路径存在敏感信息泄露
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: 深信服
product: 深信服应用交付
published: '2023-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gNSIYyn_XM_ZwQjYVikVGcM6_SSVw-NjR7OokLAAHlnhvb2Zb1BTg7YIgTDC22NNO2MWpdJWqUu0Shq3d3MDsNUDzeqph0Po3DrZHKXjbyKpuHzGoeCcIDUxjFd6kTbAODn6lvE2
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E6%B7%B1%E4%BF%A1%E6%9C%8D-%E5%BA%94%E7%94%A8%E4%BA%A4%E4%BB%98%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F-sys_user.conf-%E8%B4%A6%E5%8F%B7%E5%AF%86%E7%A0%81%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E.md
- https://bbs.decoyit.com/thread-590-1-1.html
- https://blog.csdn.net/e4f5g6h/article/details/152163778
---

# 深信服应用交付报表 /sys/sys_user.conf 路径存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gNSIYyn_XM_ZwQjYVikVGcM6_SSVw-NjR7OokLAAHlnhvb2Zb1BTg7YIgTDC22NNO2MWpdJWqUu0Shq3d3MDsNUDzeqph0Po3DrZHKXjbyKpuHzGoeCcIDUxjFd6kTbAODn6lvE2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：深信服应用交付
- **收录日期**：2023-03-13
- **PoC 状态**：Not yet public

## 描述

深信服应用交付报表系统/tmp/updateme/sinfor/ad/sys/sys_user.conf文件未做严格的身份验证，造成敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E6%B7%B1%E4%BF%A1%E6%9C%8D-%E5%BA%94%E7%94%A8%E4%BA%A4%E4%BB%98%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F-sys_user.conf-%E8%B4%A6%E5%8F%B7%E5%AF%86%E7%A0%81%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E.md
- https://bbs.decoyit.com/thread-590-1-1.html
- https://blog.csdn.net/e4f5g6h/article/details/152163778
