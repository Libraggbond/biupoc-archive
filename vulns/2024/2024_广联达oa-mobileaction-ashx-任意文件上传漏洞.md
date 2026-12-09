---
title: 广联达OA mobileAction.ashx 任意文件上传漏洞
cve: ''
severity: 中危
type: Code-execution
vendor: 广联达
product: 广联达OA
published: '2024-08-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GkhOdrAFVx9W9QhWaBM-AfzsDwW3vbThwEGEVgdDAEI1Fd7YbcwmZPg1SOAW0OkxMum0UCJyqmiMrw6YhsQgw5MUKMqPnXwwdKFssads1k_9
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BEOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3do.asmx%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E5%86%99%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BEOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3do.asmx%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xc_214/article/details/142378215
- https://cn-sec.com/archives/3182565.html
- https://www.ddpoc.com/DVB-2023-4256.html
---

# 广联达OA mobileAction.ashx 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GkhOdrAFVx9W9QhWaBM-AfzsDwW3vbThwEGEVgdDAEI1Fd7YbcwmZPg1SOAW0OkxMum0UCJyqmiMrw6YhsQgw5MUKMqPnXwwdKFssads1k_9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Code-execution
- **影响产品**：广联达OA
- **收录日期**：2024-08-05
- **PoC 状态**：Not yet public

## 描述

广联达OA存在任意文件上传漏洞。此漏洞是由于mobileAction.ashx对用户发送的请求缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BEOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3do.asmx%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E5%86%99%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BEOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3do.asmx%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xc_214/article/details/142378215
- https://cn-sec.com/archives/3182565.html
- https://www.ddpoc.com/DVB-2023-4256.html
