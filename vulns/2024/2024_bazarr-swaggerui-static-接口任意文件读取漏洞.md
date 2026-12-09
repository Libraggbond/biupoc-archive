---
title: Bazarr swaggerui static 接口任意文件读取漏洞
cve: ''
severity: 中危
type: Info-Disclosure
vendor: morpheus65535
product: Bazarr
published: '2024-07-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yann9nTwoBa7Ez3yHWGf7vGNrN7bjd-TWHFYD3ddKWoiinfLdkSztEyzaDEW8Ds_58uq7XsAr0BRU98WlJLxuYkfYSdEAYcHkncsx1xlmCTC
references:
- https://avd.aliyun.com/detail?id=AVD-2024-40348
- https://github.com/ibaiw/2024Hvv/blob/main/Bazarr%20swaggerui%E7%BB%84%E4%BB%B6%E7%9B%AE%E5%BD%95%E7%A9%BF%E8%B6%8A%E5%AF%BC%E8%87%B4%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_46381222/article/details/144204171
- https://qkl.seebug.org/vuldb/ssvid-99883
- https://github.com/adysec/POC/blob/main/wpoc/Bazarr/Bazarr%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96(CVE-2024-40348).md
- https://cn-sec.com/archives/3041028.html
- https://www.secevery.com/toBugInfo?id=1815690280037425154
- https://rivers.chaitin.cn/blog/cqj60n90lnedo7thpt5g
---

# Bazarr swaggerui static 接口任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yann9nTwoBa7Ez3yHWGf7vGNrN7bjd-TWHFYD3ddKWoiinfLdkSztEyzaDEW8Ds_58uq7XsAr0BRU98WlJLxuYkfYSdEAYcHkncsx1xlmCTC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Info-Disclosure
- **影响产品**：Bazarr
- **收录日期**：2024-07-30
- **PoC 状态**：Not yet public

## 描述

Bazarr v1.4.3 存在任意文件读取漏洞。此漏洞是由于 /api/swaggerui/static 对用户访问的URI缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-40348
- https://github.com/ibaiw/2024Hvv/blob/main/Bazarr%20swaggerui%E7%BB%84%E4%BB%B6%E7%9B%AE%E5%BD%95%E7%A9%BF%E8%B6%8A%E5%AF%BC%E8%87%B4%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_46381222/article/details/144204171
- https://qkl.seebug.org/vuldb/ssvid-99883
- https://github.com/adysec/POC/blob/main/wpoc/Bazarr/Bazarr%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96(CVE-2024-40348).md
- https://cn-sec.com/archives/3041028.html
- https://www.secevery.com/toBugInfo?id=1815690280037425154
- https://rivers.chaitin.cn/blog/cqj60n90lnedo7thpt5g
