---
title: DedeCMS select_images_post 远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: dedecms
product: Dede CMS
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4nuIi1umK11KnpF_2XmJyexGACN6Fao_vNoX4TeyiD640-zH2ef85zcXQoFhU-iEja-dO9d4dTjYQFlCvQk8TFe_Fm8vSPX0zn378tuB
references:
- https://isecurity.huawei.com/security/wiki/ips/detail?threatId=746750
---

# DedeCMS select_images_post 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4nuIi1umK11KnpF_2XmJyexGACN6Fao_vNoX4TeyiD640-zH2ef85zcXQoFhU-iEja-dO9d4dTjYQFlCvQk8TFe_Fm8vSPX0zn378tuB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：Dede CMS
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

DedeCMS 存在远程代码执行漏洞。此漏洞是由于select_images_post接口对上传的文件校验不正确导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://isecurity.huawei.com/security/wiki/ips/detail?threatId=746750
