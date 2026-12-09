---
title: 浙大恩特客户资源管理系统 /entsoft/ProductAction.entphone;.js 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传,AI
vendor: 浙大恩特
product: 浙大恩特客户资源管理系统
published: '2025-06-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OA2nCBEG1AyI2HgR1nn3KaPEYzAIoXwjZq5rgFXEBmbaG7z3zoxNU3GStlzMyEka5J0UUa9N1a2BIh-HsadkFpUngs_EjsJeNabht421uI2vakXFJWbn8OHVZ-M2HHIRiPe9G7IpLUxmm7AB-7xCoHfIzSUfmw
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E5%92%8Csql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3767453.html
- https://stack.chaitin.com/techblog/detail/178
- https://blog.csdn.net/qq_44905116/article/details/137118512
- https://developer.aliyun.com/article/1376004
- https://cn-sec.com/archives/2221249.html
- https://cn-sec.com/archives/2207177.html
- https://www.ctfiot.com/144862.html
- https://www.ddpoc.com/poc/DVB-2023-5393.html
- https://www.mhtsec.com/229/
- https://zhuanlan.zhihu.com/p/1961836312861577773
---

# 浙大恩特客户资源管理系统 /entsoft/ProductAction.entphone;.js 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OA2nCBEG1AyI2HgR1nn3KaPEYzAIoXwjZq5rgFXEBmbaG7z3zoxNU3GStlzMyEka5J0UUa9N1a2BIh-HsadkFpUngs_EjsJeNabht421uI2vakXFJWbn8OHVZ-M2HHIRiPe9G7IpLUxmm7AB-7xCoHfIzSUfmw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传,AI
- **影响产品**：浙大恩特客户资源管理系统
- **收录日期**：2025-06-06
- **PoC 状态**：Not yet public

## 描述

浙大恩特客户资源管理系统是一款针对企业客户资源管理的软件产品，旨在帮助企业高效地管理和利用客户资源，提升销售和市场营销的效果。该系统的/ProductAction.entphone 接口存在文件上传漏洞，攻击者可以通过该漏洞上传任意恶意JSP文件，从而可能导致远程代码执行攻击。此漏洞可能对系统的完整性和安全性产生严重影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E5%92%8Csql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3767453.html
- https://stack.chaitin.com/techblog/detail/178
- https://blog.csdn.net/qq_44905116/article/details/137118512
- https://developer.aliyun.com/article/1376004
- https://cn-sec.com/archives/2221249.html
- https://cn-sec.com/archives/2207177.html
- https://www.ctfiot.com/144862.html
- https://www.ddpoc.com/poc/DVB-2023-5393.html
- https://www.mhtsec.com/229/
- https://zhuanlan.zhihu.com/p/1961836312861577773
