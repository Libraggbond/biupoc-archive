---
title: 金蝶云星空 /Kingdee.BOS.WebApi.ServicesStub.AuthService.ValidateLoginInfo.common.kdsvc 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: 金蝶
product: 金蝶云星空
published: '2026-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bCsU9drvviDIITNfAkaevwfsMHuUv0mxGpFkpJ6Ej_RIIZEXqiv8Y3-JzDaK4JuUS7hUQxUqbDdYoc_JdgXDlNxiCAN_u5JUJCL2PdEWf6vJ4ZdLoBpP_rEvWTHCNpz_kXwXrhZE0l5ypIufIacZFiiQdkMsR9G4R_Um1I_51D9fUJAj
references:
- https://zhousa.com/archives/89836.html
- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E8%9D%B6/%E9%87%91%E8%9D%B6%E4%BA%91-%E6%98%9F%E7%A9%BAServiceGateway%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/Domren/articles/18735535
- https://nvd.nist.gov/vuln/detail/CVE-2025-6761
- https://www.secrss.com/articles/55737
- https://www.lmboke.com/archives/jin-die-yun-xing-kong-fan-xu-lie-hua-yuan-cheng-dai-ma-zhi-xing-lou-dong
- https://github.com/projectdiscovery/nuclei-templates/issues/7991
- https://zhuanlan.zhihu.com/p/644669676
---

# 金蝶云星空 /Kingdee.BOS.WebApi.ServicesStub.AuthService.ValidateLoginInfo.common.kdsvc 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bCsU9drvviDIITNfAkaevwfsMHuUv0mxGpFkpJ6Ej_RIIZEXqiv8Y3-JzDaK4JuUS7hUQxUqbDdYoc_JdgXDlNxiCAN_u5JUJCL2PdEWf6vJ4ZdLoBpP_rEvWTHCNpz_kXwXrhZE0l5ypIufIacZFiiQdkMsR9G4R_Um1I_51D9fUJAj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：金蝶云星空
- **收录日期**：2026-01-09
- **PoC 状态**：Not yet public

## 描述

金蝶云星空系统中，/Kingdee.BOS.WebApi.ServicesStub.AuthService.ValidateLoginInfo.common.kdsvc 接口存在命令执行漏洞，该接口在处理用户请求参数时缺乏有效的安全校验，攻击者可构造恶意请求触发服务器执行任意系统命令，从而实现远程命令执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhousa.com/archives/89836.html
- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E8%9D%B6/%E9%87%91%E8%9D%B6%E4%BA%91-%E6%98%9F%E7%A9%BAServiceGateway%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/Domren/articles/18735535
- https://nvd.nist.gov/vuln/detail/CVE-2025-6761
- https://www.secrss.com/articles/55737
- https://www.lmboke.com/archives/jin-die-yun-xing-kong-fan-xu-lie-hua-yuan-cheng-dai-ma-zhi-xing-lou-dong
- https://github.com/projectdiscovery/nuclei-templates/issues/7991
- https://zhuanlan.zhihu.com/p/644669676
