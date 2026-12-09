---
title: 佳会视频会议 attachment 任意文件读取漏洞
cve: ''
severity: 中危
type: Info-Disclosure
vendor: ''
product: 佳会视频会议
published: '2024-07-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bQfUj9Xvcyrbb3hI3jlkmMob0kxt5cYIdKAAFSW0TW4p7fnatghsHyppANlj-o8gdDhSR3TpmCRj1d5UN7Toff456t70JU9Uz4cdu0nNaQ
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BD%B3%E4%BC%9A%E8%A7%86%E9%A2%91%E4%BC%9A%E8%AE%AE/%E4%BD%B3%E4%BC%9A%E8%A7%86%E9%A2%91%E4%BC%9A%E8%AE%AEattachment%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://blog.csdn.net/weixin_45790890/article/details/142219173
- https://cn-sec.com/archives/2763010.html
- https://cn-sec.com/archives/2761748.html
---

# 佳会视频会议 attachment 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bQfUj9Xvcyrbb3hI3jlkmMob0kxt5cYIdKAAFSW0TW4p7fnatghsHyppANlj-o8gdDhSR3TpmCRj1d5UN7Toff456t70JU9Uz4cdu0nNaQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Info-Disclosure
- **影响产品**：佳会视频会议
- **收录日期**：2024-07-27
- **PoC 状态**：Not yet public

## 描述

佳会视频会议存在任意文件读取漏洞。此漏洞是由于attachment接口对于用户发送的请求缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E4%BD%B3%E4%BC%9A%E8%A7%86%E9%A2%91%E4%BC%9A%E8%AE%AE/%E4%BD%B3%E4%BC%9A%E8%A7%86%E9%A2%91%E4%BC%9A%E8%AE%AEattachment%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://blog.csdn.net/weixin_45790890/article/details/142219173
- https://cn-sec.com/archives/2763010.html
- https://cn-sec.com/archives/2761748.html
