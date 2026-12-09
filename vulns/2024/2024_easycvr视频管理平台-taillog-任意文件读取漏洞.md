---
title: EasyCVR视频管理平台 taillog 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: EasyCVR
published: '2024-12-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/g3e3FzYIy9H_ZyjLDmTvGKKMf-CkA5kYsi3afxxhlEW682rIX4eEwubWTg4slZIh9JBtANCZPngUBw33zWKqX7Pf44e02guswrreruT6TCr-IIVvmQ
references:
- https://github.com/adysec/POC/blob/main/wpoc/EasyCVR/EasyCVR%E8%A7%86%E9%A2%91%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0taillog%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_63512120/article/details/144589838
- https://blog.csdn.net/alpha/article/details/154057890
- https://cn-sec.com/archives/3561950.html
- https://cn-sec.com/archives/3480710.html
- https://wiki.shikangsi.com/post/5450/
- https://github.com/Nriver/wy876-POC
- https://pentest-tools.com/vulnerabilities-exploits/easycvr-video-management-arbitrary-file-read_26007
- https://blog.csdn.net/qq_41904294/article/details/144302291
---

# EasyCVR视频管理平台 taillog 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g3e3FzYIy9H_ZyjLDmTvGKKMf-CkA5kYsi3afxxhlEW682rIX4eEwubWTg4slZIh9JBtANCZPngUBw33zWKqX7Pf44e02guswrreruT6TCr-IIVvmQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：EasyCVR
- **收录日期**：2024-12-16
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/EasyCVR/EasyCVR%E8%A7%86%E9%A2%91%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0taillog%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_63512120/article/details/144589838
- https://blog.csdn.net/alpha/article/details/154057890
- https://cn-sec.com/archives/3561950.html
- https://cn-sec.com/archives/3480710.html
- https://wiki.shikangsi.com/post/5450/
- https://github.com/Nriver/wy876-POC
- https://pentest-tools.com/vulnerabilities-exploits/easycvr-video-management-arbitrary-file-read_26007
- https://blog.csdn.net/qq_41904294/article/details/144302291
