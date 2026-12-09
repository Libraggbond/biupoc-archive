---
title: 'founder-newsedit-detect: 方正全媒体采编系统'
cve: ''
severity: 低危
type: ''
vendor: 方正
product: Founder方正全媒体采编系统
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/founder-newsedit-detect.yaml
biupoc_url: https://poc.biu.life/ti/yS_etGjqJ9XNTgyoyTfY1w89ysue8GuiKEA-oCQZzOjAcXVoEiAExDFwUqvgQ-jEwn66AX1MfBLFDvmHP9IqwI2_tzwOGRZqmAgqBPEzQg
references:
- http://www.founder.com.cn/
- http://www.founder.com.cn/wx/Business/media/index.html
- http://www.founder.com.cn/Business/media/Products/mtcp/show/1226.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9FreportCenter.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3548048.html
- http://m.people.cn/n4/2021/0603/c3351-15028168.html
- https://cn-sec.com/archives/3836006.html
- http://www.founder.com.cn/News/index/show/1518.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8syn.do%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- http://cb.zgnt.net:443/
---

# founder-newsedit-detect: 方正全媒体采编系统

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yS_etGjqJ9XNTgyoyTfY1w89ysue8GuiKEA-oCQZzOjAcXVoEiAExDFwUqvgQ-jEwn66AX1MfBLFDvmHP9IqwI2_tzwOGRZqmAgqBPEzQg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Founder方正全媒体采编系统
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

方正全媒体采编系统

## PoC

```yaml
id: founder-newsedit-detect

info:
  name: 方正全媒体采编系统
  author: zan8in
  severity: info
  verified: true
  description: |-
    方正全媒体采编系统
  tags: 方正,采编,founder
  created: 2025/03/13

rules:
  r0:
    request:
      method: GET
      path: /newsedit/e5workspace/Login.jsp
    expression: response.status == 200 && response.body.bcontains(b'<title>全媒体采编') && response.body.bcontains(b'/e5workspace/security/pubkey.do')
expression: r0()
```

独立文件：[`pocs/2025/2025_founder-newsedit-detect-方正全媒体采编系统.yaml`](../../pocs/2025/2025_founder-newsedit-detect-方正全媒体采编系统.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/founder-newsedit-detect.yaml
- http://www.founder.com.cn/
- http://www.founder.com.cn/wx/Business/media/index.html
- http://www.founder.com.cn/Business/media/Products/mtcp/show/1226.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9FreportCenter.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3548048.html
- http://m.people.cn/n4/2021/0603/c3351-15028168.html
- https://cn-sec.com/archives/3836006.html
- http://www.founder.com.cn/News/index/show/1518.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8syn.do%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- http://cb.zgnt.net:443/
