---
title: 用友GRP-U8 FileUpload 任意文件上传漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: 用友
product: 用友GRP-U8
published: '2024-05-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lOg0DKrsoqNeUfMOZDn1TrQG05O6ycw2ix-ksJ4qlYyJ6x7mBeQ28qHa_khdMqnQWMiowOUttegGfUyUDiSGsp_wdcCbRJ2fX2WW
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BGRP-U8-FileUpload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://www.cnblogs.com/pursue-security/p/17685037.html
- https://blog.csdn.net/qq_36618918/article/details/135199281
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-GRP-U8-UploadFileData-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://vulners.com/seebug/SSV:90890
- https://blog.csdn.net/m0_73334898/article/details/142771417
- https://www.ddpoc.com/DVB-2021-1959.html
- https://gitea.com/Run0nceEx/POC
- https://cn-sec.com/archives/1859527.html
- https://cloud.baidu.com/article/2773426
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-u8-UploadFileData-fileupload.yaml
---

# 用友GRP-U8 FileUpload 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lOg0DKrsoqNeUfMOZDn1TrQG05O6ycw2ix-ksJ4qlYyJ6x7mBeQ28qHa_khdMqnQWMiowOUttegGfUyUDiSGsp_wdcCbRJ2fX2WW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：用友GRP-U8
- **收录日期**：2024-05-09
- **PoC 状态**：Not yet public

## 描述

用友GRP-U8中存在任意文件上传漏洞，此漏洞是由于未充分验证用户输入FileUpload的数据所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BGRP-U8-FileUpload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://www.cnblogs.com/pursue-security/p/17685037.html
- https://blog.csdn.net/qq_36618918/article/details/135199281
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-GRP-U8-UploadFileData-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://vulners.com/seebug/SSV:90890
- https://blog.csdn.net/m0_73334898/article/details/142771417
- https://www.ddpoc.com/DVB-2021-1959.html
- https://gitea.com/Run0nceEx/POC
- https://cn-sec.com/archives/1859527.html
- https://cloud.baidu.com/article/2773426
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-u8-UploadFileData-fileupload.yaml
