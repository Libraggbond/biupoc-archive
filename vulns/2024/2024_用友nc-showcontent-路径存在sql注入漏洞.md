---
title: 用友NC /showcontent 路径存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2024-01-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XkpEU-dCfT9i3kt99ENS_gHvmicTWieCpIdL5gASURsC4xgN9vM1Hz6MXnWuZeDxFCHLM7JSG6R-cl-6EmTWmDPo3KFlIsnhVR23VA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-showcontent%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2671889.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9Fshow_download_content%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-nc-evalschedule-pkevalset-sqli.html
- https://blog.csdn.net/qq_34780861/article/details/137336070
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01110
- https://cn-sec.com/archives/3128713.html
- https://cn-sec.com/archives/3135949.html
- https://avd.aliyun.com/detail?id=AVD-2025-1792299
- https://zone.ci/aliyun/ali_nonvd/375471.html
---

# 用友NC /showcontent 路径存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XkpEU-dCfT9i3kt99ENS_gHvmicTWieCpIdL5gASURsC4xgN9vM1Hz6MXnWuZeDxFCHLM7JSG6R-cl-6EmTWmDPo3KFlIsnhVR23VA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2024-01-24
- **PoC 状态**：Not yet public

## 描述

用友NC show_download_content 接口存在SQL注入漏洞，攻击者可以利用此漏洞获取服务器敏感信息，进一步利用可能造成服务器沦陷

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-showcontent%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2671889.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9Fshow_download_content%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-nc-evalschedule-pkevalset-sqli.html
- https://blog.csdn.net/qq_34780861/article/details/137336070
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01110
- https://cn-sec.com/archives/3128713.html
- https://cn-sec.com/archives/3135949.html
- https://avd.aliyun.com/detail?id=AVD-2025-1792299
- https://zone.ci/aliyun/ali_nonvd/375471.html
