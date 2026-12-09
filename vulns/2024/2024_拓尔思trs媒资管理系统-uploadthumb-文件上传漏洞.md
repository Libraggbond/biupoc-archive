---
title: 拓尔思TRS媒资管理系统 uploadThumb 文件上传漏洞
cve: ''
severity: 中危
type: Code-execution
vendor: ''
product: 拓尔思TRS媒资管理系统
published: '2024-07-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6M27Zs-7j3l_YJ00pMvGYAxj-psI_E3jp17KZMAzKLzhJPlEuv__jrFhCdDFG2hTj2KloCSRXEcsiGSAqnY7KJZJ9rVoMqxJELL_OjtCT2cJqQ0lKPL7_g
references:
- https://github.com/zan8in/wy876-POC/blob/main/%E6%8B%93%E5%B0%94%E6%80%9DTRS%E5%AA%92%E8%B5%84%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%8B%93%E5%B0%94%E6%80%9DTRS%E5%AA%92%E8%B5%84%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FuploadThumb%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.pa55w0rd.online/trs/
- https://bbs.decoyit.com/thread-775-1-1.html
- https://blog.csdn.net/m0_72210904/article/details/140805081
- https://blog.csdn.net/weixin_57543652/article/details/142140279
- https://www.6cloudtech.com/portal/article/index/id/1267.html
- https://github.com/zan8in/wy876-POC
- https://avd.aliyun.com/detail?id=AVD-2022-1418797
---

# 拓尔思TRS媒资管理系统 uploadThumb 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6M27Zs-7j3l_YJ00pMvGYAxj-psI_E3jp17KZMAzKLzhJPlEuv__jrFhCdDFG2hTj2KloCSRXEcsiGSAqnY7KJZJ9rVoMqxJELL_OjtCT2cJqQ0lKPL7_g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Code-execution
- **影响产品**：拓尔思TRS媒资管理系统
- **收录日期**：2024-07-27
- **PoC 状态**：Not yet public

## 描述

拓尔思TRS媒资管理系统存在文件上传漏洞。此漏洞是由于uploadThumb接口对用户上传的文件缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/wy876-POC/blob/main/%E6%8B%93%E5%B0%94%E6%80%9DTRS%E5%AA%92%E8%B5%84%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%8B%93%E5%B0%94%E6%80%9DTRS%E5%AA%92%E8%B5%84%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FuploadThumb%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.pa55w0rd.online/trs/
- https://bbs.decoyit.com/thread-775-1-1.html
- https://blog.csdn.net/m0_72210904/article/details/140805081
- https://blog.csdn.net/weixin_57543652/article/details/142140279
- https://www.6cloudtech.com/portal/article/index/id/1267.html
- https://github.com/zan8in/wy876-POC
- https://avd.aliyun.com/detail?id=AVD-2022-1418797
