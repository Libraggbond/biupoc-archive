---
title: 飞企互联 OA FEwork /remoteServlet 远程代码执行漏洞
cve: ''
severity: 严重
type: 代码执行,两高一弱2025
vendor: 飞企互联
product: 飞企互联OA FEwork
published: '2025-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VytOLJi_L-gasnwB713-rsT-jHXRPsmlTPa0bcgb67Bo2EHYIbu96UmEjyO2i6jkxF1KviKNoCrMnA_eY8j-Mtlj0fTae8cKYXnVrESIIhqNAWEdLXQ447E
references:
- https://www.ddpoc.com/DVB-2024-6656.html
- https://cn-sec.com/archives/4218789.html
- https://www.ddpoc.com/DVB-2023-4992.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94-FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0ProxyServletUti%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/4547018.html
- https://www.zhihu.com/question/652641802/answer/1927524838223901200
---

# 飞企互联 OA FEwork /remoteServlet 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VytOLJi_L-gasnwB713-rsT-jHXRPsmlTPa0bcgb67Bo2EHYIbu96UmEjyO2i6jkxF1KviKNoCrMnA_eY8j-Mtlj0fTae8cKYXnVrESIIhqNAWEdLXQ447E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行,两高一弱2025
- **影响产品**：飞企互联OA FEwork
- **收录日期**：2025-08-21
- **PoC 状态**：Not yet public

## 描述

飞企互联FE Work是飞企公司推出的基于互联网时代的轻办公平台，是一款真正让企业迈向互联网的轻办公产品。飞企互联FE Work /remoteServlet接口存在远程代码执行漏洞，未经身份验证的攻击者可以通过该漏洞远程执行任意代码，从而控制目标服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6656.html
- https://cn-sec.com/archives/4218789.html
- https://www.ddpoc.com/DVB-2023-4992.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94-FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0ProxyServletUti%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/4547018.html
- https://www.zhihu.com/question/652641802/answer/1927524838223901200
