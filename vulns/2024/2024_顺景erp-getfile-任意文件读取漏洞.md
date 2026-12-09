---
title: 顺景ERP GetFile 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 顺景ERP
published: '2024-11-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DgeKMuS5wnDZjRFhruACsUpa1nbmFoNrnoTqP8FNhw5KBqvA5w-RTXEkQuQ_vwOaqU0vmJgb_uocGEeyRa-bLh5vm1nH
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%A1%BA%E6%99%AFERP/%E9%A1%BA%E6%99%AFERP%E7%B3%BB%E7%BB%9FGetFile%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_41904294/article/details/144240111
- https://www.secevery.com/toBugInfo?id=1863552419764158465
- https://www.ddpoc.com/DVB-2024-8533.html
- https://cn-sec.com/archives/3442609.html
- https://cn-sec.com/archives/3442771.html
- https://www.ddpoc.com/DVB-2024-8511.html
- https://cn-sec.com/archives/3852565.html
- https://blog.csdn.net/m0_66808441/article/details/146780502
- https://blog.csdn.net/xc_214/article/details/144074623
---

# 顺景ERP GetFile 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DgeKMuS5wnDZjRFhruACsUpa1nbmFoNrnoTqP8FNhw5KBqvA5w-RTXEkQuQ_vwOaqU0vmJgb_uocGEeyRa-bLh5vm1nH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：顺景ERP
- **收录日期**：2024-11-22
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%A1%BA%E6%99%AFERP/%E9%A1%BA%E6%99%AFERP%E7%B3%BB%E7%BB%9FGetFile%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_41904294/article/details/144240111
- https://www.secevery.com/toBugInfo?id=1863552419764158465
- https://www.ddpoc.com/DVB-2024-8533.html
- https://cn-sec.com/archives/3442609.html
- https://cn-sec.com/archives/3442771.html
- https://www.ddpoc.com/DVB-2024-8511.html
- https://cn-sec.com/archives/3852565.html
- https://blog.csdn.net/m0_66808441/article/details/146780502
- https://blog.csdn.net/xc_214/article/details/144074623
