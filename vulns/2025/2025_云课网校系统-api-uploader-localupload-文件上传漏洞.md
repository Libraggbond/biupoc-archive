---
title: 云课网校系统 /api/uploader/localupload 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 云课网校系统
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MG_C8vgnJ8sNCXLNFUVrEO-ULE25nAnk9yR2rMuVqdVA3_2KFHrDSWLwuSugRYZCwfwwya-bvvCkvnZndjL6WYCnfLjXyooOQWe6lRuiZjXM8jMpHeAP
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E4%BA%91%E8%AF%BE%E7%BD%91%E6%A0%A1%E7%B3%BB%E7%BB%9F/%E4%BA%91%E8%AF%BE%E7%BD%91%E6%A0%A1%E7%B3%BB%E7%BB%9F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(DVB-2024-6594).md
- https://blog.csdn.net/m0_50125527/article/details/148696807
- https://mvip.tophant.com/detail/1816025259300753408
- https://www.secevery.com/toBugInfo?id=1816377311482781698
- https://github.com/admin772/POC
---

# 云课网校系统 /api/uploader/localupload 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MG_C8vgnJ8sNCXLNFUVrEO-ULE25nAnk9yR2rMuVqdVA3_2KFHrDSWLwuSugRYZCwfwwya-bvvCkvnZndjL6WYCnfLjXyooOQWe6lRuiZjXM8jMpHeAP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：云课网校系统
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

云课网校系统 localupload接口存在任意文件上传漏洞，未经身份验证远程攻击者可利用该漏洞代码执行，写入WebShell,进一步控制服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/%E4%BA%91%E8%AF%BE%E7%BD%91%E6%A0%A1%E7%B3%BB%E7%BB%9F/%E4%BA%91%E8%AF%BE%E7%BD%91%E6%A0%A1%E7%B3%BB%E7%BB%9F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(DVB-2024-6594).md
- https://blog.csdn.net/m0_50125527/article/details/148696807
- https://mvip.tophant.com/detail/1816025259300753408
- https://www.secevery.com/toBugInfo?id=1816377311482781698
- https://github.com/admin772/POC
