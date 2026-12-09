---
title: 金蝶EAS /easportal/tools/appUtil.jsp 路径存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 金蝶
product: 金蝶EAS
published: '2023-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CyzJP6GfSH7z5FSYj-0l7Yt73MBR9je-cJ2mlZcr1ODtEdvZPhlFiyhbi81xWBdbyXAFCPJvOX20VLtd59F25V_5kxA6sENjnw0HIEU62BY1oIiFcFJ_UkOeUPHLpdcYTeHDuyeI
references:
- https://cn-sec.com/archives/2572160.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E8%9D%B6/%E9%87%91%E8%9D%B6EAS%E5%AD%98%E5%9C%A8appUtil.jsp%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3413737.html
- https://rivers.chaitin.cn/blog/cq94t010lnechd2447kg
- https://www.sudun.com/ask/90259.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E8%9D%B6/%E9%87%91%E8%9D%B6EAS%20myUploadFile%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://www.cnblogs.com/spmonkey/p/17843406.html
---

# 金蝶EAS /easportal/tools/appUtil.jsp 路径存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CyzJP6GfSH7z5FSYj-0l7Yt73MBR9je-cJ2mlZcr1ODtEdvZPhlFiyhbi81xWBdbyXAFCPJvOX20VLtd59F25V_5kxA6sENjnw0HIEU62BY1oIiFcFJ_UkOeUPHLpdcYTeHDuyeI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：金蝶EAS
- **收录日期**：2023-07-18
- **PoC 状态**：Not yet public

## 描述

金蝶EAS 存在任意文件上传/下载漏洞，攻击者可以上传包含恶意代码的文件，最终执行任意代码

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2572160.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E8%9D%B6/%E9%87%91%E8%9D%B6EAS%E5%AD%98%E5%9C%A8appUtil.jsp%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3413737.html
- https://rivers.chaitin.cn/blog/cq94t010lnechd2447kg
- https://www.sudun.com/ask/90259.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E8%9D%B6/%E9%87%91%E8%9D%B6EAS%20myUploadFile%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://www.cnblogs.com/spmonkey/p/17843406.html
