---
title: 大华DSS数字监控系统 /portal/attachment_downloadAtt.action 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 大华
product: 大华DSS数字监控系统
published: '2024-12-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PqSAlVT_lyPm2S9XCLAQ5ZctDq2AUMvVUZZfB1pp972JKMlcq3JsimgdYgbcg4Qn98k62Pjt0kXCmpaiEtqwidr0o6_aTF4nmVGAQrr9KCPVLl9AsPb7TFjjmJgFopXmNxF0aV4PFjCpM52M1G1h
references:
- https://cn-sec.com/archives/3510232.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8EDSS%E6%95%B0%E5%AD%97%E7%9B%91%E6%8E%A7%E7%B3%BB%E7%BB%9Fattachment_downloadAtt.action%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3548950.html
- https://blog.csdn.net/fushuang333/article/details/135536715
- https://www.cnblogs.com/pursue-security/p/17738749.html
- https://github.com/adysec/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8EDSS%E6%95%B0%E5%AD%97%E7%9B%91%E6%8E%A7%E7%B3%BB%E7%BB%9Fattachment_downloadAtt.action%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/KKleeeaa/article/details/135980655
- https://cn-sec.com/archives/3531223.html
---

# 大华DSS数字监控系统 /portal/attachment_downloadAtt.action 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PqSAlVT_lyPm2S9XCLAQ5ZctDq2AUMvVUZZfB1pp972JKMlcq3JsimgdYgbcg4Qn98k62Pjt0kXCmpaiEtqwidr0o6_aTF4nmVGAQrr9KCPVLl9AsPb7TFjjmJgFopXmNxF0aV4PFjCpM52M1G1h) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：大华DSS数字监控系统
- **收录日期**：2024-12-13
- **PoC 状态**：Not yet public

## 描述

大华DSS数字监控系统是一款高效、稳定且全面的视频监控解决方案，广泛应用于企业和组织。该系统的attachment_downloadAtt.action接口存在文件读取漏洞，攻击者无需身份验证即可利用此漏洞读取系统内部敏感文件信息，可能导致敏感数据泄露，严重威胁系统安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3510232.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8EDSS%E6%95%B0%E5%AD%97%E7%9B%91%E6%8E%A7%E7%B3%BB%E7%BB%9Fattachment_downloadAtt.action%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3548950.html
- https://blog.csdn.net/fushuang333/article/details/135536715
- https://www.cnblogs.com/pursue-security/p/17738749.html
- https://github.com/adysec/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8EDSS%E6%95%B0%E5%AD%97%E7%9B%91%E6%8E%A7%E7%B3%BB%E7%BB%9Fattachment_downloadAtt.action%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/KKleeeaa/article/details/135980655
- https://cn-sec.com/archives/3531223.html
