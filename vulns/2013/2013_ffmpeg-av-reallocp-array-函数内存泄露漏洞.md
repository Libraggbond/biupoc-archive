---
title: FFmpeg ‘av_reallocp_array’函数内存泄露漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: FFmpeg
published: '2013-11-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Bc5LY3OQg9aJJevrdG2Ht0rZ1wIjiEGjXYlHL9b58f6mXIO9LjQlOmpNNk3sy2jSCIBIsM5WolGnCWQtWxO3hp3kIzkCha0b4jIVLXaMal4L
references:
- https://stack.chaitin.com/vuldb/detail/8314d530-6a10-4498-b3b3-6ca31712a72c
---

# FFmpeg ‘av_reallocp_array’函数内存泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Bc5LY3OQg9aJJevrdG2Ht0rZ1wIjiEGjXYlHL9b58f6mXIO9LjQlOmpNNk3sy2jSCIBIsM5WolGnCWQtWxO3hp3kIzkCha0b4jIVLXaMal4L) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：FFmpeg
- **收录日期**：2013-11-24
- **PoC 状态**：Not yet public

## 描述

FFmpeg是FFmpeg团队的一套可录制、转换以及流化音视频的完整解决方案。 FFmpeg 2.0.1之前的版本中的libavutil/mem.c文件中的‘av_reallocp_array’函数中存在内存泄露漏洞。远程攻击者可利用该漏洞造成拒绝服务（空指针逆向引用）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/8314d530-6a10-4498-b3b3-6ca31712a72c
