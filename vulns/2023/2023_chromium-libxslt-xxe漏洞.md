---
title: Chromium libxslt XXE漏洞
cve: ''
severity: 高危
type: XXE
vendor: ''
product: Chromium libxslt
published: '2023-08-18 22:33:54'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/USG-2cavLwYMbsrZL7WjXunDz5qOBo2DNL9VXfyyvPwBpDoWYy7hdiWQOcbUYYur8Vw
references:
- https://github.com/xcanwin/CVE-2023-4357-Chrome-XXE
- https://blog.csdn.net/shaotaiban1097/article/details/134509544
- https://t0ngmystic.com/sec/cve-2023-4357-chrome-xxe%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96/
- https://rivers.chaitin.cn/vuldb/c89c74ec-b4b5-4c80-9e60-6541c706e5b6
- https://www.isisy.com/1522.html
- https://blog.csdn.net/pytorch8learner/article/details/149847203
- https://cn-sec.com/archives/2224207.html
- https://cloud.tencent.com/developer/article/2361214
- https://medium.com/@tvvzvpb186/chromium-xxe-flaw-exposes-local-files-cve-2023-4357-081db8b0e800
- https://swarm.ptsecurity.com/xxe-chrome-safari-chatgpt/
- https://issues.chromium.org/40066577
---

# Chromium libxslt XXE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/USG-2cavLwYMbsrZL7WjXunDz5qOBo2DNL9VXfyyvPwBpDoWYy7hdiWQOcbUYYur8Vw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XXE
- **影响产品**：Chromium libxslt
- **收录日期**：2023-08-18 22:33:54
- **PoC 状态**：Not yet public

## 描述

Google Chrome是美国谷歌（Google）公司的一款Web浏览器。 Google Chrome 116.0.5845.96 之前版本存在安全漏洞，该漏洞源于XML 中输入验证不充分，允许远程攻击者通过精心设计的 HTML 页面绕过文件访问限制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/xcanwin/CVE-2023-4357-Chrome-XXE
- https://blog.csdn.net/shaotaiban1097/article/details/134509544
- https://t0ngmystic.com/sec/cve-2023-4357-chrome-xxe%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96/
- https://rivers.chaitin.cn/vuldb/c89c74ec-b4b5-4c80-9e60-6541c706e5b6
- https://www.isisy.com/1522.html
- https://blog.csdn.net/pytorch8learner/article/details/149847203
- https://cn-sec.com/archives/2224207.html
- https://cloud.tencent.com/developer/article/2361214
- https://medium.com/@tvvzvpb186/chromium-xxe-flaw-exposes-local-files-cve-2023-4357-081db8b0e800
- https://swarm.ptsecurity.com/xxe-chrome-safari-chatgpt/
- https://issues.chromium.org/40066577
