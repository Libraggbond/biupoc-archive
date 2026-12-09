---
title: 科拓全智能停车收费系统 DoubtCarNoListFrom.aspx sql注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: ''
product: 科拓全智能停车收费系统
published: '2024-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/akM1tKNJPZlx3XhHdRRcpNoqLcU9yzMp-J3DLa9wsEEthTiwUUKgRMxAj5Fp2XoUlb7VzADOPVZPH2aThIpPM8VCbt4QnQei1gMC1DNHMJO2mq5iJ6s0T4ec9yqxzaTomqMdfw
references:
- https://github.com/Sec-Fork/POC-20241008/blob/main/%E7%A7%91%E6%8B%93%E5%85%A8%E6%99%BA%E8%83%BD%E5%81%9C%E8%BD%A6%E6%94%B6%E8%B4%B9%E7%B3%BB%E7%BB%9F/%E7%A7%91%E6%8B%93%E5%85%A8%E6%99%BA%E8%83%BD%E5%81%9C%E8%BD%A6%E6%94%B6%E8%B4%B9%E7%B3%BB%E7%BB%9FDoubtCarNoListFrom.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2021-2496.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://blog.csdn.net/qq_41904294/article/month/2024/05/01
- https://cn-sec.com/archives/3972774.html
- https://gitee.com/jacksongreen/POC/blob/main/%E7%A7%91%E6%8B%93%E5%85%A8%E6%99%BA%E8%83%BD%E5%81%9C%E8%BD%A6%E6%94%B6%E8%B4%B9%E7%B3%BB%E7%BB%9FDoubtCarNoListFrom.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 科拓全智能停车收费系统 DoubtCarNoListFrom.aspx sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/akM1tKNJPZlx3XhHdRRcpNoqLcU9yzMp-J3DLa9wsEEthTiwUUKgRMxAj5Fp2XoUlb7VzADOPVZPH2aThIpPM8VCbt4QnQei1gMC1DNHMJO2mq5iJ6s0T4ec9yqxzaTomqMdfw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：科拓全智能停车收费系统
- **收录日期**：2024-07-25
- **PoC 状态**：Not yet public

## 描述

科拓全智能停车收费系统存在sql注入漏洞，该漏洞是由于DoubtCarNoListFrom.aspx接口对用户发送的请求验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20241008/blob/main/%E7%A7%91%E6%8B%93%E5%85%A8%E6%99%BA%E8%83%BD%E5%81%9C%E8%BD%A6%E6%94%B6%E8%B4%B9%E7%B3%BB%E7%BB%9F/%E7%A7%91%E6%8B%93%E5%85%A8%E6%99%BA%E8%83%BD%E5%81%9C%E8%BD%A6%E6%94%B6%E8%B4%B9%E7%B3%BB%E7%BB%9FDoubtCarNoListFrom.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2021-2496.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://blog.csdn.net/qq_41904294/article/month/2024/05/01
- https://cn-sec.com/archives/3972774.html
- https://gitee.com/jacksongreen/POC/blob/main/%E7%A7%91%E6%8B%93%E5%85%A8%E6%99%BA%E8%83%BD%E5%81%9C%E8%BD%A6%E6%94%B6%E8%B4%B9%E7%B3%BB%E7%BB%9FDoubtCarNoListFrom.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
