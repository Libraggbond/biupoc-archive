---
title: 若依(RuoYi)管理系统 后台任意文件读取
cve: ''
severity: 高危
type: 文件读取
vendor: ruoyi
product: RuoYi
published: '2021-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/w9hOUp6b22Lk_xZOzUGUctOW7yvyzNngPCLBdt8cVCE0iYrR5H5TrK-b38ZQnYjyXVItOUvtMbgyNPS_fH99ZCCOuVOvRkqFIl0jSjo
references:
- https://github.com/tzwlhack/Vulnerability/blob/main/%E8%8B%A5%E4%BE%9D(RuoYi)%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/RuoYi%20CMS/RuoYi%20CMS%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96/
- https://bbs.huaweicloud.com/blogs/406151
- https://www.ihonker.com/thread-33318-1-1.html
- https://www.cnblogs.com/pursue-security/p/17658404.html
- http://disk.scan.cm/zlsec/zlsec_info/document/wiki/PeiQi_Wiki/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E8%8B%A5%E4%BE%9D%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E8%8B%A5%E4%BE%9D%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%20CNVD-2021-01931.md
- https://gitee.com/y_project/RuoYi-Vue/issues/IAFEH0
- https://blog.csdn.net/shaotaiban1097/article/details/130843729
- https://blog.51cto.com/u_16170213/6767703
- https://cn-sec.com/archives/2271112.html
- https://www.cnblogs.com/backlion/p/18896463
- https://cloud.tencent.com/developer/article/1821587
---

# 若依(RuoYi)管理系统 后台任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/w9hOUp6b22Lk_xZOzUGUctOW7yvyzNngPCLBdt8cVCE0iYrR5H5TrK-b38ZQnYjyXVItOUvtMbgyNPS_fH99ZCCOuVOvRkqFIl0jSjo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：RuoYi
- **收录日期**：2021-07-07
- **PoC 状态**：Not yet public

## 描述

若依管理系统是基于SpringBoot的权限管理系统,登录后台后可以读取服务器上的任意文件

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/tzwlhack/Vulnerability/blob/main/%E8%8B%A5%E4%BE%9D(RuoYi)%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/RuoYi%20CMS/RuoYi%20CMS%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96/
- https://bbs.huaweicloud.com/blogs/406151
- https://www.ihonker.com/thread-33318-1-1.html
- https://www.cnblogs.com/pursue-security/p/17658404.html
- http://disk.scan.cm/zlsec/zlsec_info/document/wiki/PeiQi_Wiki/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E8%8B%A5%E4%BE%9D%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E8%8B%A5%E4%BE%9D%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%20CNVD-2021-01931.md
- https://gitee.com/y_project/RuoYi-Vue/issues/IAFEH0
- https://blog.csdn.net/shaotaiban1097/article/details/130843729
- https://blog.51cto.com/u_16170213/6767703
- https://cn-sec.com/archives/2271112.html
- https://www.cnblogs.com/backlion/p/18896463
- https://cloud.tencent.com/developer/article/1821587
