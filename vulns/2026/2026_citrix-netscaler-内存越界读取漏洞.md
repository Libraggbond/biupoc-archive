---
title: Citrix NetScaler 内存越界读取漏洞
cve: ''
severity: 严重
type: 信息泄漏
vendor: citrix
product: Citrix NetScaler
published: '2026-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qsCu9pmnaPMFAbvycWE-_3DrzD0hc4lJdyBDuvtW0L6W7fBbn3Nl985coQkWMLBDrX0F2vCSvyZ8vmcCdZRWW7q8bJY
references:
- https://support.citrix.com/support-home/kbsearch/article?articleNumber=CTX696300
- https://www.rapid7.com/blog/post/etr-cve-2026-3055-citrix-netscaler-adc-and-netscaler-gateway-out-of-bounds-read/
- https://cloud.tencent.com/developer/article/2647870
- https://www.gm7.org/archives/64533
- https://ridgesecurity.ai/blog/citrix-netscaler-out-of-bounds-memory-read-vulnerability-cve-2025-5777/
- https://support.citrix.com/support-home/kbsearch/article?articleNumber=CTX693420
- https://www.ddpoc.com/DVB-2026-11044.html
- https://www.picussecurity.com/resource/blog/cve-2026-3055-cve-2026-4368-inside-the-netscaler-citrixbleed-3-memory-overread
- https://bishopfox.com/blog/netscaler-adc-and-gateway-advisory
- https://www.splunk.com/en_us/blog/security/citrixbleed-vulnerability-detection-mitigation.html
---

# Citrix NetScaler 内存越界读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qsCu9pmnaPMFAbvycWE-_3DrzD0hc4lJdyBDuvtW0L6W7fBbn3Nl985coQkWMLBDrX0F2vCSvyZ8vmcCdZRWW7q8bJY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：信息泄漏
- **影响产品**：Citrix NetScaler
- **收录日期**：2026-04-01
- **PoC 状态**：Not yet public

## 描述

NetScaler 在处理 wsfed/passive 端点时，会检查查询字符串中是否存在 wctx 参数。有时需要多次请求才能捕获到包含关键敏感信息（如管理员Session）的内存块。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.citrix.com/support-home/kbsearch/article?articleNumber=CTX696300
- https://www.rapid7.com/blog/post/etr-cve-2026-3055-citrix-netscaler-adc-and-netscaler-gateway-out-of-bounds-read/
- https://cloud.tencent.com/developer/article/2647870
- https://www.gm7.org/archives/64533
- https://ridgesecurity.ai/blog/citrix-netscaler-out-of-bounds-memory-read-vulnerability-cve-2025-5777/
- https://support.citrix.com/support-home/kbsearch/article?articleNumber=CTX693420
- https://www.ddpoc.com/DVB-2026-11044.html
- https://www.picussecurity.com/resource/blog/cve-2026-3055-cve-2026-4368-inside-the-netscaler-citrixbleed-3-memory-overread
- https://bishopfox.com/blog/netscaler-adc-and-gateway-advisory
- https://www.splunk.com/en_us/blog/security/citrixbleed-vulnerability-detection-mitigation.html
