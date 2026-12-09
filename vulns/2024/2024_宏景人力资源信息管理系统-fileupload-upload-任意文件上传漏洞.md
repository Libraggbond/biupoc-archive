---
title: 宏景人力资源信息管理系统 /fileupload/upload 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 宏景
product: 宏景人力资源信息管理系统
published: '2024-06-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vFXaWldct59gpXI2ootzul9F5PXaQHbsAbEafQC3-fnxuTtX2BOKESQmUcK8Wu13sgCjV2nutND4U5m4HZpbLOmEYZ91d8vawnKZpSnOHmpMwLiVIj9zlh0Q_eHHdVSeQjAHOsSyxSUMcPs
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AF%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E4%BF%A1%E6%81%AF%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FuploadLogo%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2025-8957.html
- https://gitea.com/Run0nceEx/POC
- https://github.com/eeeeeeeeee-code/POC
- https://stack.chaitin.com/poc/detail/3520
- https://www.cnblogs.com/pursue-security/p/17704105.html
- https://blog.csdn.net/qq_40550150/article/details/137384668
- https://zhuanlan.zhihu.com/p/4249525215
- https://www.secdomain.com/pdf/202305-01.pdf
- https://download.xray.cool/vul/453vul.pdf
---

# 宏景人力资源信息管理系统 /fileupload/upload 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vFXaWldct59gpXI2ootzul9F5PXaQHbsAbEafQC3-fnxuTtX2BOKESQmUcK8Wu13sgCjV2nutND4U5m4HZpbLOmEYZ91d8vawnKZpSnOHmpMwLiVIj9zlh0Q_eHHdVSeQjAHOsSyxSUMcPs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：宏景人力资源信息管理系统
- **收录日期**：2024-06-14
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AF%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E4%BF%A1%E6%81%AF%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FuploadLogo%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2025-8957.html
- https://gitea.com/Run0nceEx/POC
- https://github.com/eeeeeeeeee-code/POC
- https://stack.chaitin.com/poc/detail/3520
- https://www.cnblogs.com/pursue-security/p/17704105.html
- https://blog.csdn.net/qq_40550150/article/details/137384668
- https://zhuanlan.zhihu.com/p/4249525215
- https://www.secdomain.com/pdf/202305-01.pdf
- https://download.xray.cool/vul/453vul.pdf
