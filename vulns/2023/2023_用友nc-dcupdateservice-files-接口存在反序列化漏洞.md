---
title: 用友NC /dcupdateService/files 接口存在反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 用友NC
published: '2023-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/y1Y8fLtGXS2_4XGf9jdRlhYm0JDiud0ZwMGJz4TKZne3F6BGHyadlzbPCmMAwuB-D7j8V1l1bu48MQ1BLLipVE6ncwVmRSXWVPiGRw9uhQk0gDWgY5rurUQ
references:
- https://cn-sec.com/archives/3892894.html
- https://cn-sec.com/archives/4041889.html
- https://github.com/emadshanab/goby-poc/blob/main/Yonyou-NC-dcupdateService-Deserialization-RCE.json
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
---

# 用友NC /dcupdateService/files 接口存在反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/y1Y8fLtGXS2_4XGf9jdRlhYm0JDiud0ZwMGJz4TKZne3F6BGHyadlzbPCmMAwuB-D7j8V1l1bu48MQ1BLLipVE6ncwVmRSXWVPiGRw9uhQk0gDWgY5rurUQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友NC
- **收录日期**：2023-06-12
- **PoC 状态**：Not yet public

## 描述

用友NC是一款企业级管理软件，广泛应用于大中型企业。实现建模、开发、继承、运营、管理一体化的IT解决方案信息化平台。用友NC为C/S架构，使用Java编程 语言开发，客户端可以直接使用UClient，服务端接口为HTTP。用友NC6.5的一个页面，存在任意文件上传漏洞。漏洞产生的原因是上传文件没有类型限制，攻击者 无需身份验证的攻击者可以通过向目标系统发送特殊数据包来利用此漏洞，成功利用此漏洞的远程攻击者可以将任意文件上传至目标系统执行命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3892894.html
- https://cn-sec.com/archives/4041889.html
- https://github.com/emadshanab/goby-poc/blob/main/Yonyou-NC-dcupdateService-Deserialization-RCE.json
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
