---
title: 天锐绿盘云文档管理系统 /lddsm/main/auth.do/../../admin/activiti/uploadFile.do 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 天锐绿盾
product: 天锐绿盘云文档管理系统
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SPWV_NM5en_aKIDLYQU0nJQ98VHUv37pD0SGwym5gqwnWidTcsE5xRzKisr4hrDiisovBVuYt0fGdd6mmLshsBp3p48XtZn4dLCwT8OsTV9o0InYX1fTEwWG1mbXUrs33RWBCRCUiQYsjdSyY93uy71Snqog170FL_RI32NdFEBXgQ
references:
- https://www.gm7.org/archives/23162
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%98%E4%BA%91%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%98%E4%BA%91%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86uploadFolder%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://cn-sec.com/archives/4976257.html
- https://github.com/eeeeeeeeee-code/POC
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01244
---

# 天锐绿盘云文档管理系统 /lddsm/main/auth.do/../../admin/activiti/uploadFile.do 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SPWV_NM5en_aKIDLYQU0nJQ98VHUv37pD0SGwym5gqwnWidTcsE5xRzKisr4hrDiisovBVuYt0fGdd6mmLshsBp3p48XtZn4dLCwT8OsTV9o0InYX1fTEwWG1mbXUrs33RWBCRCUiQYsjdSyY93uy71Snqog170FL_RI32NdFEBXgQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：天锐绿盘云文档管理系统
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

天锐绿盘云文档管理系统的身份认证接口（auth.do）存在文件上传漏洞。攻击者可通过构造恶意请求，绕过系统安全限制，将危险文件（如Webshell）非法上传至服务器。该漏洞通常由于对上传文件的类型、内容或路径校验不严导致，可能直接影响系统机密性和完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/23162
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%98%E4%BA%91%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%98%E4%BA%91%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86uploadFolder%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://cn-sec.com/archives/4976257.html
- https://github.com/eeeeeeeeee-code/POC
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01244
