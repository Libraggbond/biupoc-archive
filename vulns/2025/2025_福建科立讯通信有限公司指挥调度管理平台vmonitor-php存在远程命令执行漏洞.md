---
title: 福建科立讯通信有限公司指挥调度管理平台vmonitor.php存在远程命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: 指挥调度管理平台
published: '2025-09-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6ndj3Daxmy3Mk-tuqXg1P9EJJD-6KlG_mbglAO50RNsOlgUcN3qyzjdec3kvmrOb36cpBmB2Htzyy6F0W1R6jo8jjoL-HyWLeDPHBXEEA0WnU-g4ClLLKKRS6_DasLOACVONwHuALskTPWybUZSO0C4_Z-HCjRb7GwdDIzN1
references:
- https://cn-sec.com/archives/2346302.html
- https://blog.csdn.net/scfionr/article/details/112601102
- https://cn-sec.com/archives/2627234.html
- https://cn-sec.com/archives/3755054.html
- https://cn-sec.com/archives/4013012.html
- https://cn-sec.com/archives/2413742.html
- https://github.com/eeeeeeeeee-code/POC
- https://mrxn.net/jswz/custom-zx-upload-rce.html
---

# 福建科立讯通信有限公司指挥调度管理平台vmonitor.php存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6ndj3Daxmy3Mk-tuqXg1P9EJJD-6KlG_mbglAO50RNsOlgUcN3qyzjdec3kvmrOb36cpBmB2Htzyy6F0W1R6jo8jjoL-HyWLeDPHBXEEA0WnU-g4ClLLKKRS6_DasLOACVONwHuALskTPWybUZSO0C4_Z-HCjRb7GwdDIzN1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：指挥调度管理平台
- **收录日期**：2025-09-02
- **PoC 状态**：Not yet public

## 描述

福建科立讯通信有限公司指挥调度管理平台vmonitor.php接口处存在远程命令执行漏洞，未经身份认证的攻击者可通给该漏洞远程执行命令，写入后门文件可导致服务器失陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2346302.html
- https://blog.csdn.net/scfionr/article/details/112601102
- https://cn-sec.com/archives/2627234.html
- https://cn-sec.com/archives/3755054.html
- https://cn-sec.com/archives/4013012.html
- https://cn-sec.com/archives/2413742.html
- https://github.com/eeeeeeeeee-code/POC
- https://mrxn.net/jswz/custom-zx-upload-rce.html
