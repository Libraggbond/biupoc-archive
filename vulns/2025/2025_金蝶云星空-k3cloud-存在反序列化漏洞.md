---
title: 金蝶云星空 K3Cloud 存在反序列化漏洞
cve: ''
severity: 严重
type: 远程命令执行,反序列化漏洞
vendor: 金蝶
product: 金蝶云星空
published: '2025-07-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qJuyvR-NrxQBhDwwQFT5EE9iPDF3uRFysjgvlHwSimS66gFkItoCk4w-jKzmzUv3L0Ki_rO2_oq6HAza1PqSIiYHhBFUo3kMrt7K
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E9%87%91%E8%9D%B6-K3Cloud-BinaryFormatter-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/zan8in/pocwiki/blob/main/%E9%87%91%E8%9D%B6%E6%98%9F%E7%A9%BA%E4%BA%91K3Cloud%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://www.gksec.com/K3cloud_rce.html
- https://www.cnblogs.com/ayoung/p/18551988
- https://cloud.tencent.com/developer/article/2316150
- https://www.lmboke.com/archives/jin-die-yun-xing-kong-fan-xu-lie-hua-yuan-cheng-dai-ma-zhi-xing-lou-dong
- https://cloud.tencent.com/developer/article/2353930
- https://github.com/bcvgh/Kingdee_erp_MemShell
- https://cn-sec.com/archives/2093295.html
- https://github.com/zan8in/wy876-POC/blob/main/%E9%87%91%E8%9D%B6/%E9%87%91%E8%9D%B6%E4%BA%91%E6%98%9F%E7%A9%BAUserService%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
---

# 金蝶云星空 K3Cloud 存在反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qJuyvR-NrxQBhDwwQFT5EE9iPDF3uRFysjgvlHwSimS66gFkItoCk4w-jKzmzUv3L0Ki_rO2_oq6HAza1PqSIiYHhBFUo3kMrt7K) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行,反序列化漏洞
- **影响产品**：金蝶云星空
- **收录日期**：2025-07-08
- **PoC 状态**：Not yet public

## 描述

金蝶云星空 K3Cloud 存在反序列化漏洞，攻击者可利用该漏洞服务器执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E9%87%91%E8%9D%B6-K3Cloud-BinaryFormatter-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/zan8in/pocwiki/blob/main/%E9%87%91%E8%9D%B6%E6%98%9F%E7%A9%BA%E4%BA%91K3Cloud%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://www.gksec.com/K3cloud_rce.html
- https://www.cnblogs.com/ayoung/p/18551988
- https://cloud.tencent.com/developer/article/2316150
- https://www.lmboke.com/archives/jin-die-yun-xing-kong-fan-xu-lie-hua-yuan-cheng-dai-ma-zhi-xing-lou-dong
- https://cloud.tencent.com/developer/article/2353930
- https://github.com/bcvgh/Kingdee_erp_MemShell
- https://cn-sec.com/archives/2093295.html
- https://github.com/zan8in/wy876-POC/blob/main/%E9%87%91%E8%9D%B6/%E9%87%91%E8%9D%B6%E4%BA%91%E6%98%9F%E7%A9%BAUserService%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
