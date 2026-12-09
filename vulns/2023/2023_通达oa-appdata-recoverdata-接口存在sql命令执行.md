---
title: 通达OA /appdata/recoverdata 接口存在SQL命令执行
cve: ''
severity: 高危
type: SQL注入
vendor: 通达
product: 通达OA
published: '2023-06-12 18:04:09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EsbJl42EHKHjWr0xXVWHkLcCFykfTA7pTRY6nfZeVX31fb1l1kgPzf1VaOBVm0YbS6frD8qsJFKIPKpo9GdJCNuKCaEa_uojebtCv-0nJDfJCg
references:
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://www.scribd.com/document/870380103/2025-Attack-Defense-Vulnerability-List
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
---

# 通达OA /appdata/recoverdata 接口存在SQL命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EsbJl42EHKHjWr0xXVWHkLcCFykfTA7pTRY6nfZeVX31fb1l1kgPzf1VaOBVm0YbS6frD8qsJFKIPKpo9GdJCNuKCaEa_uojebtCv-0nJDfJCg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：通达OA
- **收录日期**：2023-06-12 18:04:09
- **PoC 状态**：Not yet public

## 描述

通达OA办公系统是由北京通达信科科技有限公司开发的一款简洁实用的协同办公OA系统。通达OA 11.7版本的appcenter/appdata/recoverdata方法的key参数存在SQL注入漏洞，此漏洞支持堆叠，且数据库权限未root，攻击者可以通过漏洞获取数据库敏感数据，在获取到安装路径的条件下，可以直接获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://www.scribd.com/document/870380103/2025-Attack-Defense-Vulnerability-List
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
