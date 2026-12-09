---
title: SiberianCMS 代码注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: SiberianCMS
published: '2025-02-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DpaW0EIHeOOL_JL1bj6tOTLDejbWna59Lq_x-7VR_oghAlkUrsU7Sjuz8GqZKsIV0mxsNysIf1K-
references:
- https://www.sentinelone.com/vulnerability-database/cve-2024-41702/
- https://avd.aliyun.com/nvd/list?type=%E5%BA%94%E7%94%A8%E7%A8%8B%E5%BA%8F&page=330
- https://cve.imfht.com/product/SiberianCMS?lang=en
- https://cve.imfht.com/vendor/SiberianCMS?lang=en
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
---

# SiberianCMS 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DpaW0EIHeOOL_JL1bj6tOTLDejbWna59Lq_x-7VR_oghAlkUrsU7Sjuz8GqZKsIV0mxsNysIf1K-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：SiberianCMS
- **收录日期**：2025-02-09
- **PoC 状态**：Not yet public

## 描述

SiberianCMS是SiberianCMS公司的一个开源和免费的应用程序制造软件。 SiberianCMS 4.20.6版本存在代码注入漏洞，该漏洞源于组件HTTP GET请求处理程序的文件/app/sae/design/desktop/flat会导致跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sentinelone.com/vulnerability-database/cve-2024-41702/
- https://avd.aliyun.com/nvd/list?type=%E5%BA%94%E7%94%A8%E7%A8%8B%E5%BA%8F&page=330
- https://cve.imfht.com/product/SiberianCMS?lang=en
- https://cve.imfht.com/vendor/SiberianCMS?lang=en
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
