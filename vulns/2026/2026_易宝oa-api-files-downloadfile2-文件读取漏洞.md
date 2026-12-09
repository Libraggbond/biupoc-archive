---
title: 易宝OA /api/files/DownloadFile2 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 易宝
product: 易宝OA
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eFLcbAdYUP28r-ghw9clgx2iwoG3eoSE1hnMtS7tdKp1xwDLsO8YNQmNJBhPfxSltapdxagWRdxmM44tahlxli50yCQ69CAM3BHsVK8
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%98%93%E5%AE%9DOA/%E6%98%93%E5%AE%9DOA%E7%B3%BB%E7%BB%9FDownloadFile%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/2301_80115097/article/details/139864858
- https://blog.csdn.net/qq_36334672/article/details/136448952
- https://cn-sec.com/archives/tag/%E6%98%93%E5%AE%9Doa%E7%B3%BB%E7%BB%9F%E6%BC%8F%E6%B4%9E
---

# 易宝OA /api/files/DownloadFile2 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eFLcbAdYUP28r-ghw9clgx2iwoG3eoSE1hnMtS7tdKp1xwDLsO8YNQmNJBhPfxSltapdxagWRdxmM44tahlxli50yCQ69CAM3BHsVK8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：易宝OA
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

易宝OA是上海易宝软件有限公司推出的一款企业级办公自动化系统，为企业提供流程审批、文档管理、协同办公、人力资源、财务管理等综合解决方案。该系统采用 .NET 技术架构，支持流程自定义、表单定制、移动办公等功能，广泛应用于制造业、服务业、政府机构等企事业单位。易宝OA /api/files/DownloadFile2 接口存在文件读取漏洞，攻击者可通过 pathType 参数进行路径穿越攻击，读取服务器上的任意文件，包括配置文件、源代码等敏感信息，造成严重的信息泄露风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%98%93%E5%AE%9DOA/%E6%98%93%E5%AE%9DOA%E7%B3%BB%E7%BB%9FDownloadFile%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/2301_80115097/article/details/139864858
- https://blog.csdn.net/qq_36334672/article/details/136448952
- https://cn-sec.com/archives/tag/%E6%98%93%E5%AE%9Doa%E7%B3%BB%E7%BB%9F%E6%BC%8F%E6%B4%9E
